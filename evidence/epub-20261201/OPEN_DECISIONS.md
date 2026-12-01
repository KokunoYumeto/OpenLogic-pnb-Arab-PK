# Open decisions

Model: GPT-6 Astra Pro (OpenAI). Mode: ChatGPT Pro. Reasoning effort: not exposed by this runtime.

## D001 — Runtime attribution
The runtime identifies the model as GPT-6 Astra Pro but exposes no named reasoning-effort setting. Credit the disclosed model and ChatGPT Pro mode; record the unavailable effort explicitly rather than inventing an Ultra or max setting. Preserve all historical model and effort credits.

## D002 — Source-package requirement and source-copy exclusion
The requested Indonesian standalone rebuildable source package necessarily contains its source units, tools, and vendored rendering dependencies. Treat this explicitly requested adapted edition package as a deliverable under the prompt’s “Whatever this task asks you to deliver … always goes in” rule. Do not embed the original uploaded ZIP or unmodified reference readers; do not copy input trees into other returned ZIPs. Tool changes and rebuild scripts are delivered separately for the other editions.

## D003 — Operating-system adaptation
The reference drivers contain Windows-only process controls and MiKTeX switches. Reproduce their substantive steps in Python with explicit return-code checks and logs on Linux. Preserve mathematical and translated source bytes; font substitution, maxwidth unwrapping, and TeX syntax normalization occur only in build overlays.

## D004 — Checkpoint cadence
Checkpoint numbering starts at 01, no earlier than 45 minutes after the run starts; subsequent checkpoints are at 45-minute intervals. Checkpoints contain current deliverables, new tools, records, and logs, without the uploaded source trees or any earlier checkpoint archive. Final packaging retains all checkpointed work products and records.

## D005 — Current sources and historical sync ledgers
The supplied November tree is authoritative. Earlier ledger byte lengths record an intermediate integration state and can differ after later errata/editorial work. Bind checks to the actual supplied bytes, retain the historical ledger as provenance, and broaden Javanese comparison to every changed flattened unit since its reference release.

## D006 — Malformed generated diagram alternatives
Several TeX4ht-generated image alternatives contain incomplete or XML-forbidden numeric entities. They are converter output, not translated prose. Replace only those malformed alternatives with a neutral mathematical-diagram description in the edition language; preserve each SVG and record original alternatives and their hashes. Do not globally remove characters from the body.

## D007 — Generated text-token shorthand
TeX4ht changes the caret category code and breaks the upstream uppercase shorthand parser. Resolve exact !!^ shorthand in build overlays using the original localization macros and their exact singular/plural/article branch logic. This corrects a converter defect without editing a translation.

## D008 — Requested regenerated figures that happen to match prior bytes
The no-source-copies rule is applied to unchanged supplied source files and references. All 70 Punjabi SVGs were rerendered from the November source with verification; most unchanged figures reproduce the prior SVG bytes. The specifically requested verified diagram set includes those figures because omitting them would make the required reader-diagrams deliverable incomplete. No prior source tree is bundled. Empty diagnostic logs are not source copies merely because an attached empty placeholder has the same empty-file hash.

## D009 — Strict XML before Javanese DOM normalization
LuaXML HTML recovery was independently shown to corrupt entity-encoded mathematical relations. Options considered were reconstructing damaged formulas after recovery or removing the structural triggers before the DOM pass. The latter preserves the complete formula token stream and lets the converter run its own math filter on well-formed XML. Two source-layout adapters group the diagonal-ellipsis superscript base and center an already text-mode table. Entity serialization and malformed image alternatives are normalized before strict XML validation. Any fallback parsing rejects the build.

## D010 — Standalone and combined cross-volume links
An EPUB cannot resolve an internal link into a separately distributed EPUB. Standalone Tamil cross-scope references therefore link to an internal scope note naming the exact current companion/main file and retain the current reference number. The combined 722-unit reader rewrites those same keyed references to their real internal targets. No unverified publication URL is invented.

## D011 — Native SVG visibility and proof geometry
Schema validity and exact-byte reproduction are necessary but do not prove readable rendering. Keep the edition's own SVG geometry and all mathematical content. Project only image-bearing MathML containers into valid XHTML image/table layouts, retaining image-free subtrees as native MathML with inherited display styling. Begin TeX4ht proof-picture capture before premises and labels are constructed, rather than capturing already contaminated boxes at DisplayProof. Verify with both a minimal fixture and actual packaged pages, then regenerate both independent outputs. Treat prior schema-clean candidates as intermediate evidence, not final deliverables.

## D012 — Deterministic SVG definitions
Sort unpainted SVG definition nodes only when equivalent renders differ in their declaration order. Preserve IDs, path data, style, geometry and painted-node order, and prove equality after canonicalization. Do not reorder painted shapes or use an earlier reader's diagrams as replacement content.

## D014 — Explicit reader word boundaries after native control words
Eleven Javanese and nineteen Tamil boundaries involve native Cut/FalseCl/FalseInt control-word macros whose trailing source blanks are consumed by TeX because the definitions have no xspace behavior. These are distinguished from converter-lost TeX glue. The reader adapter may restore the separation literally written in the source as a typography adjustment, with each exact source excerpt recorded. It must not add a gap where the source has none, change a word or formula, or describe these cases as recovered TeX glue. Generated contents copies are synchronized only to verified target-heading boundaries.

## D013 — Retaining obsolete checkpoint diagnostics
A later fresh build can remove obsolete SVG names from the extracted audit work folders. The final archive must still hold the work saved in earlier checkpoints, while an obsolete resource must not be mistaken for part of a current reader. Current versions supersede earlier candidate versions at their ordinary paths; missing diagnostic files are retained byte for byte under `records/checkpoint-history/checkpoint_NN/`, with an explicit original-to-retained path map in `CHECKPOINT_FILE_COVERAGE.json`. No checkpoint ZIP is embedded, overwritten, renamed or deleted.

## D015 — Source-typed text inside the power-tower label
The Javanese source types the label as `\text {$y$ angka $2$}`. TeX4ht incorrectly turns its word into a single italic mathematical identifier. Leaving that output would retain its letters but lose the source's distinction between text and variables. The adapter therefore restores `mi(y)`, `mtext( angka )`, and `mn(2)` at the one exact source-bound location. Its receipt proves the source bytes, old/new spelling, unique occurrence and NFKC-equivalent nonwhitespace tokens. This is a converter repair; the wording is unchanged. No general Unicode normalization of the book is permitted.

## D016 — Persistent TeX rerun notice with stable references
The successful Javanese log still contains the generic label-rerun notice after four passes. The options were to ignore it, repeat the whole expensive conversion, or isolate whether any reference data still changed. One extra identical TeX-only pass in a separate copied overlay left AUX, XREF, both contents files and BBL byte-identical, including every label, citation and CrossWord record. The stable current values are accepted; the notice and the proof of stability are retained. This does not waive EPUBCheck: its final reports have zero warnings, errors and fatal diagnostics.

## D017 — Container-specific validator applicability
EPUBCheck validates EPUB containers. The Indonesian HTML archive's explicit EPUBCheck row therefore remains NOT_APPLICABLE, with its stated reason and the separate XML/link/unit checks; it is not relabelled PASS. Its XHTML counterparts in the EPUB pass EPUBCheck. Every one of the six EPUB files must still have a clean EPUBCheck 5.3.0 report. The aggregate gate accepts this narrow, explained HTML-container case and no unresolved applicable check.
