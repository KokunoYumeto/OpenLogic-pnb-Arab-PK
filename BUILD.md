# اوپن لاجک متن — پنجابی شاہ مکھی

<!-- olp-26.12-build:begin -->
## Open Logic 26.12 (`a699128f`) — بلڈ / Build

ایہ ریپوزٹری اپ سٹریم OpenLogic دے اندر `locale/pnb` دے ناں نال رکھو تے ہیٹھ دتیاں کمانڈاں `locale/pnb` وچ چلاؤ۔ Place this repository inside upstream OpenLogic (commit `a699128f`) as `OpenLogic/locale/pnb` and run these commands in `locale/pnb`:

```sh
latexmk open-logic-complete          # open-logic-complete-pnb.pdf        (01-open-logic-pnb-nastaliq-a699128f.pdf)
latexmk open-logic-complete-naskh    # open-logic-complete-naskh-pnb.pdf  (02-open-logic-pnb-naskh-a699128f.pdf)
latexmk open-logic-debug             # open-logic-debug-pnb.pdf
cd content/sets-functions-relations/sets
latexmk -xelatex sets
```

Requirements: a full TeX Live installation (XeLaTeX, latexmk, BibTeX, babel); the Noto Nastaliq Urdu, Noto Naskh Arabic and Noto Serif fonts are included in `fonts/` (SIL Open Font License 1.1, see `fonts/NOTICE.md`); Python 3.11 or later with `python3 -m pip install -r requirements-native-links.txt` for the PDF link coverage (see `README.md`).

ہیٹھلے حصے v0.4.2 تک دیاں ریلیزاں دا پرانا بلڈ دسدے نیں۔ The sections below describe the cumulative-master build of releases v0.1.0–v0.4.2 and are kept for those releases.

## پرانا بلڈ / Earlier build (v0.1.0–v0.4.2)
<!-- olp-26.12-build:end -->


ایہ اوپن لاجک پروجیکٹ دے متن دا اے آئی نال کیتا گیا پنجابی شاہ مکھی ترجمہ اے۔ انگریزی ماخذ دی مقررہ Git نظرثانی 9620cc73f9c8e0ad003c514a5d3748f29611c4c0 اے۔ پنجابی ماخذ translation/ وچ، تے انگریزی ماخذ upstream/ وچ اے۔

- [اوپن لاجک پروجیکٹ دے مصنف تے حصہ پاؤن والے](https://openlogicproject.org/people/)
- [مقررہ انگریزی ماخذ](https://github.com/OpenLogicProject/OpenLogic/tree/9620cc73f9c8e0ad003c514a5d3748f29611c4c0)
- [اوپن لاجک دے ہور ترجمے](https://github.com/KokunoYumeto/OpenLogic-translations)

نسخ تے نستعلیق PDF لئی پوری تدوین جوگ LaTeX فائل کھولو۔ نال دِتے فانٹ، سٹائل، خاکے تے حوالیاں دی فہرست اوہناں فائلاں دے نال رکھو۔

## Build from the extracted source

The two cumulative masters contain the reading sequence. The editable translation tree also includes the four alternative drivers. Keep the extracted directory structure. On Windows with XeLaTeX and BibTeX installed, run the guarded build once for each profile.

~~~powershell
./tools/build_cumulative_pdf.ps1 -InputDirectory . -Profile naskh
./tools/build_cumulative_pdf.ps1 -InputDirectory . -Profile nastaliq
~~~

To regenerate the cumulative masters from the individual translated units, run:

~~~powershell
python -X utf8 tools/build_cumulative_reader.py --inventory reader/placement.json --source-manifest reader/source-manifest.jsonl --output ./assembly --source-archive ./assembly/open-logic-pnb-sources.zip
~~~

To build the illustrated HTML and EPUB 3, install Python with fonttools, lxml and PyMuPDF, and install Pandoc. Use a fresh output directory. The bundled SVGs let you rebuild from the checked diagram assets. Add an EPUBCheck JAR path to run conformance validation.

~~~powershell
./tools/web/build_cumulative_web.ps1 -Assembly . -Output ./web-output -VerifiedDiagrams ./reader/diagrams
./tools/web/build_cumulative_web.ps1 -Assembly . -Output ./web-check -VerifiedDiagrams ./reader/diagrams -EPUBCheckJar C:/path/to/epubcheck.jar
~~~

Run the web command without the VerifiedDiagrams parameter to regenerate all diagrams from the included TikZ source under the TeX guard.

The HTML and its CSS, fonts and diagrams belong in the same relative directory structure. The EPUB includes these resources. SHA256SUMS identifies the contents of this source archive.

The text is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See LICENSE.md and upstream/LICENSE.md. The Noto fonts and the derived Gödel delimiter subset are covered by the SIL Open Font License 1.1. The two exact modal symbol outlines derive from Young Ryu’s TX fonts. See tools/web/txfonts-source/Txfonts-NOTICE.txt and Txfonts-GPL.txt for their separate license and document-embedding exception.
