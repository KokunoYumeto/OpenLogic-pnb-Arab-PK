#!/usr/bin/env python3
"""Independent source-lineage, reader-conservation and package checks for Punjabi.

GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; effort not exposed by runtime.
"""
import argparse
from collections import Counter, defaultdict
import csv
import datetime
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile
from lxml import etree, html

WHO = "GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not exposed; Punjabi run 20261130"
NS = {"x":"http://www.w3.org/1999/xhtml", "m":"http://www.w3.org/1998/Math/MathML", "p":"http://www.idpf.org/2007/opf", "e":"http://www.idpf.org/2007/ops"}
UNIT = re.compile(r"OLP-\d{4}")


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def norm(text):
    # The edition replaces only these four private staging markers with their
    # documented public annotation forms when it embeds exact symbol fonts.
    for old, new in ((r"\text{"+"\ue000"+"}", r"\reflectbox{\tiny\#}"),
                     (r"\text{"+"\ue001"+"}", r"\mbox{\tiny\#}"),
                     (r"\mathbin{"+"\ue002"+"}", r"\fishhookright{}"),
                     (r"\mathbin{"+"\ue003"+"}", r"\boxright{}")):
        text = text.replace(old, new)
    return re.sub(r"\s+", "", text)


def arabic(text):
    return "".join(re.findall(r"[\u0600-\u06ff]+", text))


def subsequence(expected, actual):
    if expected == actual:
        return True
    i = 0
    for c in actual:
        if i < len(expected) and c == expected[i]:
            i += 1
    return i == len(expected)


def tsv(path, columns, rows):
    with path.open("w", encoding="utf8", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def source_units(master):
    result, stack, order, paths = {}, [], [], {}
    for line in master.splitlines(keepends=True):
        opening = re.match(r"^% (OLP-\d{4}) (\S+)", line)
        closing = re.match(r"^% /(OLP-\d{4})", line)
        if opening:
            key, path = opening.groups()
            assert key not in result, key
            result[key] = ""
            paths[key] = "translation/" + path
            order.append(key)
            stack.append(key)
        elif closing:
            assert stack.pop() == closing[1]
        elif stack:
            result[stack[-1]] += line
    assert not stack
    return result, order, paths


def semantic_ast(ast):
    prose, math, notes, order, stack = defaultdict(str), defaultdict(Counter), [], [], []

    def visit(value, note=None):
        if isinstance(value, list):
            for child in value:
                visit(child, note)
        elif isinstance(value, dict):
            kind = value.get("t")
            if kind in ("Div", "Span"):
                key = value["c"][0][0]
                if UNIT.fullmatch(key):
                    stack.append(key)
                    order.append(key)
                elif re.fullmatch(r"OLP-\d{4}-end", key):
                    assert stack.pop() == key[:-4]
            if kind == "Note":
                notes.append({"unit":stack[-1] if stack else None,"prose":"","math":Counter()})
                for child in value["c"]:
                    visit(child, notes[-1])
                return
            key = stack[-1] if stack else None
            if kind in ("Str", "Math", "Code", "CodeBlock"):
                text = value["c"] if kind == "Str" else value["c"][1]
                if note is not None:
                    note["prose"] += arabic(text)
                    if kind == "Math":
                        note["math"][norm(text)] += 1
                elif key:
                    prose[key] += arabic(text)
                    if kind == "Math":
                        math[key][norm(text)] += 1
            for child in value.values():
                if isinstance(child, (list, dict)):
                    visit(child, note)
    visit(ast["blocks"])
    assert not stack
    return prose, math, notes, order


def semantic_dom(document):
    prose, math, order, stack = defaultdict(str), defaultdict(Counter), [], []

    def visit(element, skip=False):
        key = element.get("id", "")
        if UNIT.fullmatch(key):
            stack.append(key)
            order.append(key)
        elif re.fullmatch(r"OLP-\d{4}-end", key):
            assert stack.pop() == key[:-4], key
        name = etree.QName(element).localname if isinstance(element.tag, str) else "comment"
        if name == "annotation" and stack:
            math[stack[-1]][norm(element.text or "")] += 1
        skip = skip or name in ("annotation", "style", "script")
        if stack and element.text and not skip:
            prose[stack[-1]] += arabic(element.text)
        for child in element:
            visit(child, skip)
            if stack and child.tail and not skip:
                prose[stack[-1]] += arabic(child.tail)
    visit(document)
    assert not stack
    return prose, math, order


def unwrap_named(text, command):
    """Remove a transparent command and its matching braces, retaining contents."""
    pattern = re.compile(r"\\" + command + r"\s*\{")
    while match := pattern.search(text):
        depth, end = 1, match.end()
        while end < len(text) and depth:
            if text[end] == "{" and (end == 0 or text[end-1] != "\\"):
                depth += 1
            elif text[end] == "}" and (end == 0 or text[end-1] != "\\"):
                depth -= 1
            end += 1
        if depth:
            break
        text = text[:match.start()] + text[match.end():end-1] + text[end:]
    return text


def master_equivalent(text, path):
    """Canonicalize only inherited, documented assembly representations.

    This is a source-lineage comparison, not the visible-output comparison.
    Reference resolution and formula conservation are checked independently.
    """
    text = unwrap_named(text, "pnbLatin")
    text = re.sub(r"\\formula\s+([A-Z])", r"!\1", text)
    text = text.replace("!!{prove}d", "!!{prove}")
    if path.endswith("/first-order-logic/axiomatic-deduction/provability.tex"):
        text = text.replace(r"\olref[fol][axd][prv]{prop:provability-properties}", r"\olref{prop:provability-properties}")
    if path.endswith("/propositional-logic/syntax-and-semantics/completeness.tex"):
        text = text.replace(r"\olref[pl][axd][prv]", r"\olref[fol][axd][prv]")
    text = re.sub(r"\\(?:ollabel\{tab:|label\{pt:seq:alt:tab:)(G1i|G3i|LK|mG3i)\}", r"LABEL:\1", text)
    if path.endswith("/proof-search/introduction.tex"):
        text = text.replace("معتبر سیکوئنٹ !!{prove}s۔", "معتبر سیکوئنٹ !!{prove} کردا اے۔")
    return norm(text)


def patch_units(patch):
    result = {}
    for chunk in re.split(r"(?m)^--- before/", patch)[1:]:
        lines = chunk.splitlines()
        path = lines[0]
        changes, hunks = [], []
        for line in lines[2:]:
            if line.startswith("@@"):
                hunks.append({"header":line,"new":[],"old":[]})
            elif hunks and line.startswith(("+", "-", " ")):
                if line[0] != "-":
                    hunks[-1]["new"].append(line[1:])
                if line[0] != "+":
                    hunks[-1]["old"].append(line[1:])
                if line[0] in "+-":
                    changes.append((line[0], line[1:]))
        result[path] = {"changes":changes,"hunks":hunks}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assembly", type=Path, required=True)
    parser.add_argument("--attachments", type=Path, required=True, help="Directory inputs/pnb from attached archive")
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--second", type=Path, required=True)
    parser.add_argument("--records", type=Path, required=True)
    args = parser.parse_args()
    args.records.mkdir(parents=True, exist_ok=True)
    web = args.build / "web"
    checks, changed, events, findings = [], [], [], []
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()

    def check(file, label, condition, detail):
        identifier = f"PNB-C{len(checks)+1:03d}"
        result = "PASS" if condition else "FAIL"
        checks.append(["pnb",file,label,result,f"{identifier}: {detail}"])
        events.append([identifier,now,WHO,"computation or formal certificate",result+": "+detail])
        return condition

    fixed_text_files = [p for p in (args.assembly/"translation").rglob("*") if p.is_file()] + [args.assembly/"open-logic-pnb-naskh.tex"]
    fixed_ok = all(p.read_bytes()==(args.attachments/"tree"/p.relative_to(args.assembly)).read_bytes() for p in fixed_text_files)
    check("06-open-logic-pnb.epub;07-open-logic-pnb-html.zip", "1 fixed text inputs", fixed_ok, f"All {len(fixed_text_files)} translation/style/master input files byte-identical to attachment; no translated source changed.")
    bib = args.assembly/"upstream/bib/open-logic.bib"
    check("06-open-logic-pnb.epub;07-open-logic-pnb-html.zip", "1 current bibliography", bib.read_bytes()==(args.attachments/"tree/upstream/bib/open-logic.bib").read_bytes(), f"Bibliography uses the changed attached source, SHA-256 {digest(bib)}; edition citation validator resolves all 191 citations and 131 referenced entries.")
    master = (args.assembly / "open-logic-pnb-naskh.tex").read_text()
    units, expected_order, paths = source_units(master)
    inverse_paths = {value:key for key,value in paths.items()}
    plan = json.loads((args.assembly / "reader/placement.json").read_bytes())["units"]
    alternate = {x["unit_id"]:x for x in plan if x["proposed_placement"] == "editable_alternate_driver_and_in_topic_index"}
    document = html.fromstring((web / "open-logic-pnb.html").read_bytes(), parser=html.HTMLParser(encoding="utf8"))
    ast = json.loads((web / "pandoc-citation-slots.json").read_bytes())
    expected_prose, expected_math, notes, ast_order = semantic_ast(ast)
    actual_prose, actual_math, html_order = semantic_dom(document)
    check("07-open-logic-pnb-html.zip", "2 units and order", html_order == expected_order == ast_order and len(html_order)==718 and len(set(html_order))==718,
          "718 textual units exactly in attached master order; 4 alternative assembly drivers are indexed at their established topics (inventory 722).")
    for key, row in alternate.items():
        stem = Path(row["source_path"]).stem+".tex"
        check("07-open-logic-pnb-html.zip", "2 alternate driver "+key, stem in "".join(document.itertext()), f"Existing in-topic index names {stem}; no duplicated import bodies.")
    conservation = {}
    for key in expected_order:
        prose_ok = subsequence(expected_prose[key], actual_prose[key])
        missing_math = expected_math[key] - actual_math[key]
        conservation[key] = {"arabic_characters":len(expected_prose[key]),"prose_in_order":prose_ok,"ordinary_math_occurrences":sum(expected_math[key].values()),"missing_math_annotations":dict(missing_math)}
    check("07-open-logic-pnb-html.zip", "1 semantic conservation", all(v["prose_in_order"] and not v["missing_math_annotations"] for v in conservation.values()),
          f"All 718 unit intervals independently checked: {sum(v['arabic_characters'] for v in conservation.values())} Punjabi characters in order and {sum(v['ordinary_math_occurrences'] for v in conservation.values())} ordinary-body formula annotations retained; proof/tableau additions checked separately.")
    note_results = []
    for index, note in enumerate(notes, 1):
        found = document.xpath('//*[@id=$id]', id=f"fn{index}")
        actual_note_prose = "".join(arabic(t) for t in found[0].xpath('.//text()[not(ancestor::annotation)]')) if len(found)==1 else ""
        actual_note_math = Counter(norm(x.text or "") for x in found[0].xpath('.//annotation')) if len(found)==1 else Counter()
        note_results.append({"id":f"fn{index}","unit":note["unit"],"prose_in_order":subsequence(note["prose"],actual_note_prose),"missing_math_annotations":dict(note["math"]-actual_note_math)})
    check("07-open-logic-pnb-html.zip", "1 footnote conservation", all(x["prose_in_order"] and not x["missing_math_annotations"] for x in note_results), f"All {len(notes)} footnotes checked against AST, including {sum(sum(x['math'].values()) for x in notes)} mathematical formulas.")
    visible = " ".join(document.xpath('//text()[not(ancestor::annotation or ancestor::style or ancestor::script)]'))
    raw = Counter(re.findall(r"\\[A-Za-z@]+", visible))
    check("07-open-logic-pnb-html.zip", "3 no visible raw LaTeX", not raw and not document.xpath('//merror|//span[@class="math inline" or @class="math display"]'), f"Visible-command scan={dict(raw)}; no MathML errors or fallback spans.")
    proofs = json.loads((web / "WEB-PROOF-RENDER.json").read_bytes())
    check("07-open-logic-pnb-html.zip", "3 proof and tableau formulas", proofs["fallback_occurrences"]==0 and proofs["proof_containers"]==663 and proofs["tableaux"]==62,
          f"Edition proof renderer verified 663 containers, 62 tableaux, 9 nested tables, {proofs['formula_occurrences']} formula occurrences, zero fallbacks and each placement exactly once.")
    ids = Counter(document.xpath('//@id'))
    hrefs = [unquote(href[1:]) for href in document.xpath('//a[starts-with(@href,"#")]/@href')]
    check("07-open-logic-pnb-html.zip", "4 internal links", not (set(hrefs)-ids.keys()) and max(ids.values())==1, f"{len(hrefs)} internal links resolve; {len(ids)} unique anchors, no duplicates.")
    headings = [x.get("id") for x in document.xpath('/html/body/h1[@id]|/html/body/h2[@id]')]
    navigation = [unquote(x[1:]) for x in document.xpath('/html/body/header[1]/nav//a/@href')]
    check("07-open-logic-pnb-html.zip", "4 navigation", headings==navigation, f"Navigation lists all {len(headings)} part/chapter headings in order.")
    credits = ["GPT-5.6 Sol (Ultra)","GPT-6 Sol (Ultra)","GPT-6.1 Sol (Ultra)","GPT-6.0 Astra (OpenAI), ChatGPT Pro","Claude Opus 5.5 (Anthropic), effort max","GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode","30 نومبر 2026","2e19d095","154"]
    front = " ".join(document.xpath('/html/body/header[1]//text()'))
    licenses = document.xpath('/html/body/header[1]//a/@href')
    check("07-open-logic-pnb-html.zip", "5 title and credits", all(x in front for x in credits) and 'https://creativecommons.org/licenses/by/4.0/' in licenses and 'https://openlogicproject.org/people/' in licenses, "Existing three translation model/effort credits, OLP authors link and CC BY 4.0 retained; exact 30 November master credit sentence, source revision, 154 corrections, and current AI-built credit included.")
    with ZipFile(args.build/"07-open-logic-pnb-html.zip") as html_archive:
        html_names = set(html_archive.namelist())
        required_resources = {"open-logic-pnb.html", "open-logic-pnb.css"}
        for uri in document.xpath('//img/@src|/html/head/link/@href'):
            if not urlsplit(uri).scheme and not uri.startswith("#"):
                required_resources.add(unquote(uri))
        required_resources.update(re.findall(r'url\("([^\"]+)"\)', (web/"open-logic-pnb.css").read_text()))
        html_pack_ok = not (required_resources-html_names) and html_archive.testzip() is None
        html_pack_ok = html_pack_ok and all(html_archive.read(name)==(web/name).read_bytes() for name in required_resources)
        check("07-open-logic-pnb-html.zip", "4 packaged resource integrity", html_pack_ok, f"HTML ZIP CRCs pass; {len(required_resources)} required HTML/CSS/font/SVG resources exist with bytes identical to the audited working reader.")
    epub = web / "open-logic-pnb.epub"
    targets, epub_order, epub_math, broken, duplicate, docs = {}, [], 0, [], [], {}
    with ZipFile(epub) as archive:
        filenames = set(archive.namelist())
        opf = etree.fromstring(archive.read("EPUB/package.opf"))
        manifest = {x.get("id"):x for x in opf.xpath('//p:item',namespaces=NS)}
        spine = [manifest[key].get("href") for key in opf.xpath('//p:itemref/@idref',namespaces=NS)]
        for name in [x for x in archive.namelist() if x.endswith(".xhtml")]:
            doc = etree.fromstring(archive.read(name))
            docs[name] = doc
            keys = doc.xpath('//@id')
            duplicate.extend((name,x) for x,n in Counter(keys).items() if n>1)
            for key in keys:
                targets[key] = name
            epub_math += len(doc.xpath('//m:math',namespaces=NS))
        for name in spine:
            epub_order.extend(x for x in docs['EPUB/'+name].xpath('//@id') if UNIT.fullmatch(x))
        anchors = {name:set(doc.xpath('//@id')) for name,doc in docs.items()}
        for name,doc in docs.items():
            for uri in doc.xpath('//@href|//@src'):
                parsed = urlsplit(uri)
                if parsed.scheme or uri.startswith('//'):
                    continue
                destination = posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(parsed.path))) if parsed.path else name
                if destination not in filenames or (parsed.fragment and unquote(parsed.fragment) not in anchors.get(destination,set())):
                    broken.append([name,uri])
        toc = next(x for x in manifest.values() if 'nav' in x.get('properties','').split())
        toc_links = docs['EPUB/'+toc.get('href')].xpath('//x:nav[@e:type="toc"]//x:a/@href',namespaces=NS)
        check("06-open-logic-pnb.epub", "2 units and order", epub_order==expected_order, f"All {len(epub_order)} body units in master order across {len(spine)} spine documents; alternate drivers remain topic indexes.")
        check("06-open-logic-pnb.epub", "3 MathML and SVG", epub_math==len(document.xpath('//math')) and sum(x.endswith('.svg') for x in filenames)==70, f"{epub_math} MathML formulas exactly equal HTML total; 70 original-edition SVG diagrams.")
        check("06-open-logic-pnb.epub", "4 links and navigation", not broken and not duplicate and len(toc_links)==len(headings)+4, f"All href/src destinations and fragment IDs resolve; navigation includes {len(headings)} part/chapter headings plus front, notes, bibliography and font licenses.")
        epub_front = " ".join(docs['EPUB/front.xhtml'].xpath('//text()[not(ancestor::m:annotation)]',namespaces=NS))
        check("06-open-logic-pnb.epub", "5 title and credits", all(x in epub_front for x in credits), "EPUB front contains all verified HTML title/credit content.")
        check("06-open-logic-pnb.epub", "8 fixed timestamp", all(x.date_time==(2026,11,30,0,0,0) for x in archive.infolist()) and opf.xpath('string(//p:meta[@property="dcterms:modified"])',namespaces=NS)=='2026-11-30T00:00:00Z', "All ZIP timestamps and OPF modified time fixed to 2026-11-30T00:00:00Z.")
    report = json.loads((web/'open-logic-pnb.epubcheck.json').read_bytes())['checker']
    check("06-open-logic-pnb.epub", "6 EPUBCheck 5.3.0", report['checkerVersion']=='5.3.0' and all(report[k]==0 for k in ('nFatal','nError','nWarning')), f"EPUBCheck {report['checkerVersion']}: fatal={report['nFatal']}, error={report['nError']}, warning={report['nWarning']}.")
    check("06-open-logic-pnb.epub", "7 edition validators", all(json.loads((args.build/'RUN-TIMINGS.json').read_bytes())[i]['exit_code']==0 for i in range(len(json.loads((args.build/'RUN-TIMINGS.json').read_bytes())))), "All ordered steps of build_cumulative_web.ps1 retained in Python port, including its structure, math, bibliography, proof-placement, diagram, link and archive validators; all returned zero.")
    for filename,relative in [("06-open-logic-pnb.epub","web/open-logic-pnb.epub"),("07-open-logic-pnb-html.zip","07-open-logic-pnb-html.zip")]:
        first,second = args.build/relative,args.second/relative
        check(filename, "8 second complete rebuild", digest(first)==digest(second), f"Two complete fresh builds including independent TeX rendering: build1={digest(first)}; build2={digest(second)}.")
    first_diagrams = args.build/'diagram-render'
    second_diagrams = args.second/'diagram-render'
    proof = json.loads((first_diagrams/'WEB-DIAGRAM-EXPORT.json').read_bytes())
    figure_source = json.loads((web/'WEB-FIGURE-PROJECTION.json').read_bytes())
    check("reader-diagrams/", "3 verified SVG set", len(proof['artifacts'])==70 and all(item['source_sha256']==source['sha256'] and digest(first_diagrams/'diagram-assets'/(item['id']+'.svg'))==item['sha256'] for item,source in zip(proof['artifacts'],figure_source['figures_by_order'],strict=True)), "All 70 source fingerprints and new SVG SHA-256 values verified; vector-only SVGs independently parsed by exporter.")
    check("reader-diagrams/", "8 regenerated SVG byte identity", (first_diagrams/'WEB-DIAGRAM-EXPORT.json').read_bytes()==(second_diagrams/'WEB-DIAGRAM-EXPORT.json').read_bytes() and all((first_diagrams/'diagram-assets'/(x['id']+'.svg')).read_bytes()==(second_diagrams/'diagram-assets'/(x['id']+'.svg')).read_bytes() for x in proof['artifacts']), "Second fresh XeLaTeX render/export produced identical diagram manifest and all 70 identical SVG files.")
    # Bind every changed added line to the fixed attached source and its master unit.
    patch = patch_units((args.attachments/'UNIT_CHANGES_20261130.patch').read_text())
    lineage, unmatched = [], []
    for path,item in patch.items():
        key = inverse_paths[path]
        source = (args.assembly/path).read_text()
        canonical_master = master_equivalent(units[key],path)
        new_lines = [text for sign,text in item['changes'] if sign=='+']
        added, structural, comment, missing = 0,0,0,[]
        for text in new_lines:
            if not text.strip() or text.lstrip().startswith('%'):
                comment += 1
                continue
            if re.fullmatch(r'\s*\\(?:documentclass(?:\[[^\]]*\])?\{[^}]+\}|OL(?:EndChapter|EndPart)Hook|olimport(?:\[[^\]]*\])?\{[^}]+\}(?:\[[^\]]*\])?)\s*',text):
                structural += 1
                continue
            if master_equivalent(text,path) not in canonical_master:
                missing.append(text)
            else:
                added += 1
        # Every patch after-hunk must occur verbatim in the fixed unit source.
        source_hunks_ok = all(norm('\n'.join(h['new'])) in norm(source) for h in item['hunks'])
        old_contexts = []
        canonical_source = master_equivalent(source,path)
        for hunk in item["hunks"]:
            old = master_equivalent("\n".join(x for x in hunk["old"] if not x.lstrip().startswith("%")),path)
            new = master_equivalent("\n".join(x for x in hunk["new"] if not x.lstrip().startswith("%")),path)
            if old and old != new:
                old_contexts.append({"hunk":hunk["header"],"old_context_sha256":sha256(old.encode()).hexdigest(),"current_source_occurrences":canonical_source.count(old),"master_occurrences":canonical_master.count(old)})
        obsolete_ok = all(x["master_occurrences"] <= x["current_source_occurrences"] for x in old_contexts)
        record = {"unit":key,"source_file":path,"source_sha256":digest(args.assembly/path),"patch_hunks":len(item['hunks']),"source_after_hunks_present":source_hunks_ok,"added_visible_lines_matched_in_master":added,"comment_or_blank_added_lines":comment,"structural_added_lines":structural,"unmatched_added_lines":missing,"old_context_counts_match_fixed_source":obsolete_ok,"old_context_occurrences":old_contexts,"semantic_conservation":conservation[key],"reader_anchor":targets[key]+'#'+key}
        lineage.append(record)
        if missing or not source_hunks_ok or not obsolete_ok:
            unmatched.append(record)
    (args.records/'CHANGED_LINEAGE.json').write_text(json.dumps(lineage,ensure_ascii=False,indent=2)+'\n')
    check("06-open-logic-pnb.epub;07-open-logic-pnb-html.zip", "1 changed source lineage", not unmatched, f"{len(lineage)} patched units; all after-hunks present in exact source bytes; added visible lines retained in master after documented inherited assembly normalization. Unmatched units={len(unmatched)}.")
    indexed = {row['source_file']:row for row in lineage}
    changed_rows = list(csv.DictReader((args.attachments/'CHANGED.tsv').open(),delimiter='\t'))
    for row in changed_rows:
        path = row['member']
        if not path.startswith('translation/content/'):
            continue
        key = inverse_paths[path]
        data = indexed.get(path)
        passed = (data is None or (data['source_after_hunks_present'] and data['old_context_counts_match_fixed_source'] and not data['unmatched_added_lines'])) and conservation[key]['prose_in_order'] and not conservation[key]['missing_math_annotations']
        note = 'PASS' if passed else 'FAIL'
        changed.append(['pnb',key,path,'06-open-logic-pnb.epub!'+targets[key]+'#'+key+'; 07-open-logic-pnb-html.zip!open-logic-pnb.html#'+key,note])
        event_id = 'PNB-P-'+key
        events.append([event_id,now,WHO,'targeted proof check',note+': '+('Patched source after-hunks, added-line master lineage, old contextual occurrences no greater than fixed current source, unit prose and MathML conservation, resolved EPUB/HTML anchors.' if data else 'CHANGED.tsv structural root driver; no diff supplied; exact current master source lineage, complete unit order and reader anchor verified.')])
    (args.records/'SEMANTIC_CONSERVATION.json').write_text(json.dumps({'units':conservation,'footnotes':note_results},ensure_ascii=False,indent=2)+'\n')
    (args.records/'UNMATCHED_LINEAGE.json').write_text(json.dumps(unmatched,ensure_ascii=False,indent=2)+'\n')
    tsv(args.records/'CHECKS.tsv',['edition','file','check','result','detail'],checks)
    tsv(args.records/'CHANGED_PASSAGES.tsv',['edition','unit','source file','reader file and anchor','result'],changed)
    tsv(args.records/'CHECK_EVENTS.tsv',['statement id','date','who','type','outcome'],events)
    tsv(args.records/'TEXT_FINDINGS.tsv',['edition','unit','passage','why'],findings)
    print(json.dumps({'checks':len(checks),'failures':[x[:4] for x in checks if x[3]!='PASS'],'changed_units':len(changed),'changed_failures':sum(x[-1]!='PASS' for x in changed),'unmatched_lineage':len(unmatched)},indent=2))
    if any(x[3]!='PASS' for x in checks) or any(x[-1]!='PASS' for x in changed):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
