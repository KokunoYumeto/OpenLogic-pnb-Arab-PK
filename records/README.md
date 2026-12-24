# Records of the full reading

Every file of this edition (777 files) was read against Richard Zach's English (the master branch of OpenLogicProject/OpenLogic, e96cf52b), sentence by sentence and formula by formula, by Claude Opus 5.5 (Anthropic) at effort xhigh, from 2026-12-22 21:08 to 2026-12-23 00:40 UTC. The changes are in commit [`9202206f`](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/commit/9202206fd018d4f0c7d2a5401c0f71084b1642a2) and later commits that name this reading. A row whose reason names another model was written by that model.

- `full_reading_changes.tsv`: one row for each change: the file, the line, the kind of change, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `less` (356): words of his that had been dropped, put back;
  - `more` (287): words he does not have, taken out;
  - `meaning` (111): the meaning corrected;
  - `grammar` (151): the grammar corrected;
  - `term` (971): a term of the edition's glossary corrected;
  - `ours` (164): a correction of ours that his master does not have, taken out (it stays in our separate list of proposed corrections).
- `full_reading_ledger.tsv`: one row for each file read: its paragraphs, its changes and the places where his own text has a slip. A later row for the same file counts it again after a later change.

Where his own text has a slip (330 places), the edition keeps his reading. These places are reported to him separately and are not listed here.

## Term pass

After the full reading, each point of the edition's term list (one sense of his English written in more than one way) was decided by Claude Opus 5.5 (Anthropic) at effort xhigh on 23 December 2026: one form for each sense, read at every place against his English, with the source the form is taken from. The changes are in the commit that adds these files.

- `term_pass_decisions.tsv`: one row for each decision (84 rows; a point with several senses has a row for each): the sense of his English, the forms the edition had, the decision, the reason, the source and the places changed.
- `term_pass_changes.tsv`: one row for each change (1,788 rows, in 361 files): the file, the line, the kind, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `term` (1,422): a term set to the form decided for its sense;
  - `grammar` (80): the grammar around a changed term corrected;
  - `more` (3): words he does not have, taken out;
  - `source` (283): the source column of TERMS.tsv filled in.
- 3 of the rows (Cantor in one place and Löwenheim–Skolem in two, which the pass had not reached) were written by Claude Opus 5.5 at effort max, which gave those places the forms the edition uses in all its other places; their reasons say so.
- `TERMS.tsv` (in the top folder) has a column `source`: for each row the work its form is taken from, or `ours` where no source was found.

## Case forms

In the text the terms are tokens (`!!{formula}s` and so on), which print the word that the configuration sets, always in the direct form. 1,384 places before a postposition need the oblique (فارمولے لئی, جملیاں دا سیٹ); they were corrected on 24 December 2026 by Claude Opus 5.6 (Anthropic) at effort max: where the plural only adds an ending, it stands behind the token (`!!{proof}اں`), the other nouns are written out. 17 headings and 36 names of rules were corrected in the same way.

A second look on the same day, at the words beside the tokens, at the textbooks' own texts (introductions and summaries) and at the nouns that are written out, gave 130 more places: 55 tokens in the textbooks, 31 nouns before a postposition (مفروضے نوں, نظریے دا), کسے for the Urdu کسی (18 places), words in the wrong gender beside a token, three headings, blanks before a comma, and one sentence whose formula ran into the margin.

- `case_forms_changes.tsv`: one row for each place (1,584 rows): the file, the line, and the text before and after, with one word on each side.
