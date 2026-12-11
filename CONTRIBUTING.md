
## تیاری تے درستگی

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


## آؤٹ پٹ فائلاں / Output filenames (26.12)

- `open-logic-complete-pnb.pdf`
- `open-logic-debug-pnb.pdf`
- `open-logic-complete-naskh-pnb.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-pnb.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
