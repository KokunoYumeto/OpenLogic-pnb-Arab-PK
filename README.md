# Open Logic — پنجابی

<!-- olp-release:begin -->
## موجودہ ریلیز / Current release: [`v0.5.0-olp-a699128f`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/tag/v0.5.0-olp-a699128f)

- `01-open-logic-pnb-nastaliq-a699128f.pdf` — پورا متن، نستعلیق / complete text, Nastaliq (`latexmk open-logic-complete` → `open-logic-complete-pnb.pdf`)
- `02-open-logic-pnb-naskh-a699128f.pdf` — پورا متن، نسخ / complete text, Naskh (`latexmk open-logic-complete-naskh` → `open-logic-complete-naskh-pnb.pdf`)
- `03-open-logic-pnb-source-a699128f.zip` — ایس ریلیز دی پوری ریپوزٹری / this release's complete repository
- `SHA256SUMS.txt` — SHA-256

پچھلی ریلیز [`v0.4.2`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/tag/v0.4.2) دیاں فائلاں، EPUB تے آف لائن HTML سمیت، اوسے ریلیز وچ ملدیاں نیں۔ The files of the earlier release [`v0.4.2`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/tag/v0.4.2), including its EPUB and offline HTML, remain available in that release.
<!-- olp-release:end -->


## تیاری تے درستگی

ایہ پنجابی (شاہ مکھی) نسخہ اپ سٹریم Open Logic Project دے انگریزی متن (`a699128f`) توں مصنوعی ذہانت (AI) راہیں ترجمہ کیتا گیا اے؛ کسے آزاد انسانی یا مادری زبان دے ماہر دی نظرثانی دا دعویٰ نہیں کیتا جاندا۔ ایس نسخے وچ انگریزی متن دیاں 1011 تجویز کیتیاں درستگیاں شامل نیں جیہڑیاں ہالے اپ سٹریم نظرثانی دے انتظار وچ نیں تے `PROPOSED_CORRECTIONS_CARRIED.tsv` وچ درج نیں۔

ایس ریپوزٹری نوں OpenLogic دے اندر locale/pnb دے ناں نال کلون کرو۔ ہیٹھ دتیاں کمانڈاں پورا متن، ڈیبگ نسخہ تے اک باب تیار کردیاں نیں۔ content/ دیاں فائلاں دی درستگی لئی پل ریکویسٹ بھیجو۔ اصطلاحاں لئی TERMS.tsv ویکھو تے “اصطلاح X دا ترجمہ Y ہونا چاہیدا اے” دے ناں نال مسئلہ درج کرو۔

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Punjabi Shahmukhi

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/pnb`. Start the following commands in `locale/pnb`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This release is synchronized to the accepted upstream English baseline `a699128f` (`722/722` units). This edition carries 1011 proposed corrections to the English text that are still pending upstream review, listed in `PROPOSED_CORRECTIONS_CARRIED.tsv`.

The original credits and licenses remain in this repository. This Punjabi Shahmukhi edition is AI-translated by GPT-5.6 Sol, GPT-6 Sol, and GPT-6.1 Sol (OpenAI Codex), at reasoning effort ultra, from the upstream Open Logic Project English text, synchronized to commit `a699128f`; the 30 November 2026 English update, layout migration and documentation by GPT-6 Astra (ChatGPT Pro mode); `a699128f` synchronization, typography fixes, and visual verification by Gemini 4 Neon (Google) at extra high effort; Pass 3b typesetting fixes, visual audit, and release packaging by Claude Opus 5.5 (Anthropic) at effort high; coordination and review by Claude Opus 5.5 (Anthropic) at effort max. No independent human or native-speaker review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

New documentation: CC BY 4.0.


## آؤٹ پٹ فائلاں / Output filenames (26.12)

- `open-logic-complete-pnb.pdf`
- `open-logic-debug-pnb.pdf`
- `open-logic-complete-naskh-pnb.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-pnb.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.

## PDF دے لنک بناؤنا

ہیتھلے `latexmk` کمانڈاں لئی Python 3.11 یا نویں ورژن چاہیدا اے۔ ایس ریپوزٹری دی مڈھلی ڈائریکٹری وچ `python3 -m pip install -r requirements-native-links.txt` چلاؤ۔ جے Python دا ہور اجرائی ناں یا تھاں اے تے `PYTHON` نوں اوہ اجرائی فائل مقرر کرو۔

## Native PDF link coverage

The documented `latexmk` commands use Python 3.11 or later to keep each PDF
link aligned with its linked text or graphic. From this repository's root,
install the pinned Python dependencies into the interpreter used for building:

```sh
python3 -m pip install -r requirements-native-links.txt
```

Set `PYTHON` to that interpreter's executable when it is not `python3`.
The build writes `<source>-<language>.olp-links.json.gz` beside each PDF.
It records the converter and helper hashes, the exact source XDV, link scopes,
glyph and graphic coverage, and the complete page-preservation checks.
The converter stops with an explicit finding when a coverage proof remains open.
The existing `latexmk` commands also apply when started in a content subdirectory.

This addition: CC BY 4.0 (GPT-6 Astra (ChatGPT Pro mode)).
