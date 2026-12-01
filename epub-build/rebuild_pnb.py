#!/usr/bin/env python3
"""Linux port of tools/web/build_cumulative_web.ps1, with deterministic packages.

GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; effort not exposed by runtime.
The assembly is the attached 30 November Punjabi tree, with TOOL_CHANGES.patch.
"""
import argparse
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

EPOCH = "1795996800"  # 2026-11-30T00:00:00Z


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--assembly", type=Path, required=True)
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--epubcheck-jar", type=Path)
    cli.add_argument("--verified-diagrams", type=Path)
    cli.add_argument("--projections-only", action="store_true")
    cli.add_argument("--resume", action="store_true")
    args = cli.parse_args()
    src, dest = args.assembly.resolve(), args.output.resolve()
    if dest.exists() and not args.resume:
        raise ValueError("Use a fresh output directory (or --resume after an observed failure).")
    dest.mkdir(parents=True, exist_ok=True)
    tool = src / "tools/web"
    web, render = dest / "web", dest / "diagram-render"
    web.mkdir(exist_ok=True)
    render.mkdir(exist_ok=True)
    env = os.environ.copy()
    env.update(SOURCE_DATE_EPOCH=EPOCH, FORCE_SOURCE_DATE="1", PYTHONHASHSEED="0")
    timing = []

    def run(command, name, cwd=None, input=None):
        started = time.monotonic()
        with (dest / (name + ".stdout.log")).open("wb") as out, (dest / (name + ".stderr.log")).open("wb") as err:
            proc = subprocess.run(list(map(str, command)), cwd=cwd, env=env, input=input, stdout=out, stderr=err)
        item = {"step": name, "command": list(map(str, command)), "seconds": round(time.monotonic()-started, 3), "exit_code": proc.returncode}
        timing.append(item)
        (dest / "RUN-TIMINGS.json").write_text(json.dumps(timing, indent=2)+"\n")
        print(json.dumps(item), flush=True)
        if proc.returncode:
            raise RuntimeError(f"{name} failed: inspect {dest / (name + '.stderr.log')}")

    def py(script, *values):
        run([sys.executable, "-X", "utf8", tool / script, *values], script.removesuffix(".py"))

    for name in ("fonts", "reader", "translation", "upstream", "open-logic-pnb-naskh.tex"):
        source = src / name
        if source.is_dir():
            shutil.copytree(source, web / name, dirs_exist_ok=True)
        else:
            shutil.copyfile(source, web / name)
    for name in ("tags", "structure", "proofs", "tableaux", "displays", "figures", "notation"):
        py(f"project_web_{name}.py", web)
    if args.projections_only:
        return
    if args.verified_diagrams:
        verified = args.verified_diagrams.resolve()
        proof = json.loads((verified / "WEB-DIAGRAM-EXPORT.json").read_bytes())
        figures = json.loads((web / "WEB-FIGURE-PROJECTION.json").read_bytes())
        if proof["vector_svgs"] != figures["figures"] or len(proof["artifacts"]) != figures["figures"]:
            raise ValueError("Diagram count changed")
        assets = verified / "diagram-assets"
        for image, source in zip(proof["artifacts"], figures["figures_by_order"], strict=True):
            if image["id"] != source["id"] or image["source_sha256"] != source["sha256"]:
                raise ValueError(f"Frozen diagram identity changed: {source['id']}")
            if sha(assets / (image["id"] + ".svg")) != image["sha256"]:
                raise ValueError(f"SVG hash changed: {image['id']}")
    else:
        for name in ("fonts", "reader", "translation", "upstream", "WEB-FIGURE-PROJECTION.json"):
            source = web / name
            if source.is_dir():
                shutil.copytree(source, render / name, dirs_exist_ok=True)
            else:
                shutil.copyfile(source, render / name)
        stem = "open-logic-pnb-naskh"
        shutil.copyfile(web / "web-diagrams.tex", render / (stem + ".tex"))
        # The Windows named mutex becomes an advisory exclusive POSIX lock.
        # Only an actual successful XeTeX process can produce an export receipt.
        with (dest.parent / ".pnb-diagram-tex.lock").open("w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            run(["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", "-recorder", stem+".tex"], "diagram-xelatex", cwd=render)
            log = (render / (stem + ".log")).read_text(errors="replace")
            errors = re.findall(r"(?m)^!.*$|^Error--.*$|^I couldn.t open .*$", log)
            missing = re.findall(r"(?m)^Missing character:.*$", log)
            if errors or missing:
                raise ValueError(f"TeX errors or missing characters: {errors}, {missing}")
            receipt = {
                "schema": "pnb-cumulative-reader-build/1", "mutex": "POSIX flock .pnb-diagram-tex.lock",
                "acquired": True, "profile": "naskh", "source_sha256": sha(render / (stem+".tex")),
                "source_date_epoch": EPOCH, "status": "diagnostic_rendered",
                "processes": [{"step": "pass1", "exit_code": 0, "errors": errors, "missing_characters": missing,
                               "log_sha256": sha(render / (stem+".log")), "pdf_sha256": sha(render / (stem+".pdf"))}],
            }
            (render / "BUILD-naskh.json").write_text(json.dumps(receipt, indent=2)+"\n")
        py("export_web_figure_svgs.py", render, "--pdf", render/(stem+".pdf"), "--build-receipt", render/"BUILD-naskh.json")
        assets = render / "diagram-assets"
    run(["pandoc", web/"web-notation-projection.tex", "--from=latex+raw_tex", "--to=json", "--output="+str(web/"pandoc-proof-projection.json")], "pandoc-to-json")
    py("expand_web_math.py", web)
    py("build_web_bibliography.py", web)
    run(["pandoc", web/"pandoc-citation-slots.json", "--from=json", "--to=html5", "--standalone", "--mathml", "--metadata=title:Open Logic", "--output="+str(web/"web-math-diagnostic.html")], "pandoc-to-html")
    py("render_web_proofs.py", web)
    py("package_web_reader.py", web, "--diagram-assets", assets)
    py("package_cumulative_epub.py", web/"open-logic-pnb.html", web/"open-logic-pnb.epub")
    if args.epubcheck_jar:
        run(["java", "-jar", args.epubcheck_jar.resolve(), web/"open-logic-pnb.epub", "--json", web/"open-logic-pnb.epubcheck.json"], "epubcheck")
    # Publish only reader resources; do not include unchanged input trees.
    html_zip = dest / "07-open-logic-pnb-html.zip"
    resource_names = ["open-logic-pnb.html", "open-logic-pnb.css"]
    css = (web/"open-logic-pnb.css").read_text()
    resource_names += re.findall(r'url\("([^\"]+)"\)', css)
    resource_names += [str(p.relative_to(web)).replace(os.sep, "/") for p in (web/"diagrams").glob("*.svg")]
    resource_names += [str(p.relative_to(web)).replace(os.sep, "/") for p in (web/"fonts").iterdir() if p.suffix.lower() in (".txt", ".md")]
    with ZipFile(html_zip, "w") as archive:
        for name in sorted(set(resource_names)):
            item = ZipInfo(name, (2026, 11, 30, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, (web/name).read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    print(json.dumps({"epub_sha256": sha(web/"open-logic-pnb.epub"), "html_zip_sha256": sha(html_zip)}), flush=True)


if __name__ == "__main__":
    main()
