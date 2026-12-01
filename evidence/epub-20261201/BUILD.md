# Punjabi reflowable readers — 30 November 2026

Model: GPT-6 Astra Pro (OpenAI); mode: ChatGPT Pro; reasoning effort: not exposed by this runtime.

## Result

The final EPUB and HTML reader are built from the attached 30 November Punjabi
naskh master and fixed translation tree. All 724 translation/style/master input
files remain byte-for-byte equal to the attachment. The six changed files are
build tools under `tools/web/`; the Linux driver and independent verifier are
new. `TOOL_CHANGES.patch` records every tool change, including the new scripts.

The edition's established scope is **718 textual units plus four indexed
alternate assembly drivers**, covering its 722-unit source inventory. The four
alternate drivers (OLP-0646, OLP-0719, OLP-0720, OLP-0722) import material already
present and are named at their original topics. This follows the supplied
`Reader.alternate_drivers`/`expected` checks; no duplicate chapters are inserted.
The EPUB has **103 spine documents**, **42,930 MathML formulas**, and **70 SVG
diagrams**. Its chapter/part navigation contains 99 entries, with four additional
EPUB navigation entries for front matter, footnotes, bibliography, and font licences.

## Environment

- Linux; Python 3.12.14; lxml 6.1.1; PyMuPDF 1.26.6; fontTools 4.61.1.
- Pandoc **3.9.0.2**, exactly the requested version; no relaxed assertion.
- XeTeX 3.141592653-2.6-0.999996, TeX Live 2025/dev/Debian.
- OpenJDK 21.0.13.1; EPUBCheck **5.3.0**.
- Supplied Noto fonts and exact TX symbol font source are retained. The diagram
  TeX run needs the Open Logic style dependencies, including extarrows, mathdots,
  isomath, bussproofs, prooftrees/forest, and newtx. The final diagram logs contain
  no missing-character message and no font-shape substitution warning.
- This execution environment's initially incomplete TeX installation needed
  repaired search paths and a rebuilt xelatex format. The parent run's tool
  record describes that environment repair. A normal complete TeX Live install
  does not require these environment-specific paths.

## Rebuild commands

Extract the supplied attachment ZIP and copy `pnb/tree/` to a fresh working tree.
Keep the supplied translation, fonts, reader, and upstream files together. Apply
this delivery's patch from the tree root (it also creates `epub-build/`):

```sh
patch -p1 < /absolute/path/to/pnb/TOOL_CHANGES.patch
python -X utf8 epub-build/rebuild_pnb.py \
  --assembly . --output ../run-a \
  --epubcheck-jar /absolute/path/to/epubcheck-5.3.0/epubcheck.jar
python -X utf8 epub-build/rebuild_pnb.py \
  --assembly . --output ../run-b \
  --epubcheck-jar /absolute/path/to/epubcheck-5.3.0/epubcheck.jar
python -X utf8 epub-build/verify_pnb.py \
  --assembly . --attachments /absolute/path/to/extracted/pnb \
  --build ../run-a --second ../run-b --records ../verification
```

Both run directories must be fresh. `--resume` exists only to restart an observed
failed attempt and was used during dependency diagnosis; the final identical
outputs came from fresh `build5` and `build6` directories. Neither final build
used `--verified-diagrams`: both compiled all 70 current TikZ diagrams anew.
The optional verified-diagram route retains every source-ID and asset-hash guard
from the PowerShell original and can use the delivered `reader-diagrams/` later.

The outputs are `run-a/web/open-logic-pnb.epub`, its `open-logic-pnb.epubcheck.json`,
`run-a/07-open-logic-pnb-html.zip`, and the `diagram-assets/` plus
`WEB-DIAGRAM-EXPORT.json` under `run-a/diagram-render/`. The first two are staged
as `06-open-logic-pnb.epub` and `06-open-logic-pnb.epubcheck.json` in this delivery.
The HTML ZIP includes only its reader, CSS, required fonts/licences, and diagrams;
it includes no source tree or stale reference reader.

## Ordered port and adaptations

1. `rebuild_pnb.py` ports the PowerShell order directly: copy working inputs;
   tags → structure → proofs → tableaux → displays → figures → notation;
   compile a diagram-only TeX PDF; export verified SVGs; Pandoc LaTeX → JSON;
   expand macros; resolve citations/bibliography; Pandoc JSON → MathML HTML;
   render proof formulas; package the HTML; package/audit the EPUB; EPUBCheck.
   A POSIX flock replaces the Windows named mutex, subprocess return codes replace
   Start-Process exit handling, and MiKTeX-only `--disable-installer` is omitted.
   The SVG exporter still demands a matching successful diagnostic-build receipt,
   no TeX errors, no missing characters, exactly 70 pages, and vector-only SVGs.
2. The structure adapter removes only the paired `maxwidth` environment markers,
   before the proof/tableau/display stages. It preserves all enclosed content.
   Two wrappers occur in the current master. Explicit begin/end anchors for every
   body unit make source coverage and passage locations independently testable.
3. The synced proof-search tableau unit encloses an explicit DisplayProof in
   inline dollars. Once extracted, that became `$\hypertarget{proof-tree-613}{}$`;
   Pandoc swallowed the target as math. The proof adapter removes an inline-dollar
   pair **only** when the entire payload is one extracted proof-tree placement.
4. Independent visible-text checking discovered four existing `\text{...}`
   wrappers in proof cells containing mixed Punjabi prose and inline math.
   `ProofMath.fill` unwraps the whole text wrapper, retains the inline formulas,
   and sets the prose direction to RTL. The HTML packager now rejects visible
   raw control sequences and MathML error elements in addition to its original
   fallback, link, and duplicate-ID guards.
5. The 30 November title-page credit sentence is preserved in Punjabi. The title
   and OPF description also name the English changes through `2e19d095`, 154
   upstream proposed corrections, and this AI-built reader's model/mode. All
   earlier translation models/Ultra efforts, the Open Logic Project/author link,
   and CC BY 4.0 remain. No AI work is described as assisted.
6. All 70 SVGs are newly rendered. Source hashes changed for diagrams **44, 45,
   and 66**; the earlier findings reported only the first frozen-hash rejection.
   Visual inspection found diagram 45's new equivalence-class label and the
   lower reflexive loop collided at the old spacing. Its render adapter, gated
   by the exact original 30 November source hash, changes two horizontal gaps to
   3 cm and symmetric vertical offsets to ±2.2 cm. Text, nodes, edge direction,
   and formulas are unchanged. All 69 other SVG hashes stayed unchanged by this
   spacing adjustment. `WEB-FIGURE-PROJECTION.json` records original-source and
   actual-render hashes plus the spacing adapter.
7. `SOURCE_DATE_EPOCH=1795996800` / `FORCE_SOURCE_DATE=1` fixes TeX time to
   **2026-11-30T00:00:00Z**. EPUB `dcterms:modified` and every EPUB/HTML ZIP entry
   use the same date. Build timings are kept outside publication payloads.

## Verification and its scope

`records/CHECKS.tsv` and `records/CHECK_EVENTS.tsv` record the run's claims: 27 automated checks, one independently applied patch check, and three targeted diagram visual checks, all passing. The
independent verifier checks all unit IDs/order, every href/src target and fragment,
chapter navigation, credits, fixed dates, raw visible commands, exact original
translation input bytes, and byte identity between two complete builds.

The supplied patch has 434 unit-file diffs. `CHANGED.tsv` names one further
structural root driver (`content/content.tex`) without its diff and the changed
bibliography. Thus `CHANGED_PASSAGES.tsv` has **435 unit rows**, each with an EPUB
file/anchor and an HTML anchor. The bibliography has its own check row. For every
patched unit, all after-hunks occur in the current source; each added visible
line is found in the fixed cumulative master after narrowly defined, inherited
assembly representations (Latin direction wrappers, explicit formula commands,
known shared/alternate reference aliases, and the existing proof-token inflection).
Comment and document-wrapper changes are recorded as structural, not invented
visible prose. Old-context occurrence counts in the master never exceed those
in the fixed current source: a retained recurring formula elsewhere is not
misidentified as an obsolete passage.

For the rendered content, all **38,331 ordinary-body formula annotations** and
all **25 footnote formulas** are conserved from the final Pandoc AST. All unit
Punjabi characters occur in source order, with proof/citation insertions allowed;
all **64 footnotes** have their own checks. The edition's proof renderer separately
accounts for **4,531 proof/tableau formula occurrences**, exactly-once placements,
663 proof containers and 62 tableaux, with no fallbacks. The remaining 43 MathML
instances are navigation copies of mathematical headings. The independent
comparison expands precisely the edition's four private staging markers to their
public Gödel-delimiter/modal-symbol annotation forms; no formula is skipped.

The EPUBCheck 5.3.0 JSON beside the EPUB reports **0 fatal errors, 0 errors, and
0 warnings**. The source and reference readers are not copied into this delivery.
The exact public reader resources and newly produced diagram assets are included.

## Timings and failures resolved

The final first build's ordered subprocess time was **72.971 seconds**;
the independent second build took **72.657 seconds**. Exact per-step timings
and commands are in `RUN-TIMINGS-first.json` and `RUN-TIMINGS-second.json`.
Earlier elapsed work was dependency repair, adapters, source-lineage verification,
and visual inspection. Logs retain the observed failed attempts:
missing xelatex format; missing extarrows/mathdots packages; the initially installed
older Pandoc's raw textparagraph output; swallowed proof-tree-613; and a transient
prooftrees/forest-ext version mismatch resolved by restoring the stable Debian
prooftrees package. No such failure remains in either final build.

Final EPUB SHA-256:
`2d10145be03d811a535775044c27647feeecd918bfec0b52738c654c21b16bd7`

Final HTML ZIP SHA-256:
`4b3d226bc126cb849cb05743d4f6d91f6b3ac7f6a5e182587e37c51a5afdd8dc`
