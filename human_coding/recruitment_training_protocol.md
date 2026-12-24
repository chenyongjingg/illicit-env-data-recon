# Human double-coding: recruitment, training, blinding, analysis plan

## Why
The LLM-only coding in the v2 manuscript failed the pre-specified reliability gate (κ ≥ 0.75 on 3/10 fields; mechanism scores lowest). Results that rest on mechanism scores are downgraded to exploratory until human coding is complete. This protocol makes the human step executable without further design work.

## Recruitment
- Two coders with graduate training in environmental/criminal law, criminology or environmental science, Mandarin fluency required (all packets are Chinese).
- Paid hourly or credited as research assistants; each coder signs a conflict-of-interest declaration (no involvement in any case in the corpus).
- A third adjudicator (domain expert, independent of the two coders) resolves disagreements.

## Training
1. 60-minute briefing on the codebook (`human_coding/coding_manual_final.md`).
2. Joint coding of 8 training packets (5 randomly drawn corpus packets + 3 synthetic practice packets prepared by the authors; synthetic packets are clearly labelled and never enter the sample).
3. Clarification log is added to the manual before the sample is opened; the manual is then frozen (hash recorded).

## Blinding
- Coders see only the packet file (redacted excerpts) and the manual. They do not see LLM codings, arbitration records, price tables, or each other's sheets.
- Record order is shuffled identically for both coders.

## Sample and procedure
- All 40 coded packets (`data/records_src/RED-*.txt`), in shuffled order.
- Each coder fills `coding_sheet_template.csv` (one row per record), records start/end time and confidence (1–3).
- Disagreements on any field go to adjudication (`adjudication_form.csv`); a further 20% random sample of agreement rows is also adjudicated as an accuracy audit.
- Coders do not discuss cases during coding.

## Analysis (pre-specified)
- Run `python human_coding/kappa_human_llm.py coder1.csv coder2.csv` after both sheets are complete.
- Primary: human–human κ per field (linear-weighted for ordinal mechanism scores); target κ ≥ 0.75 on ≥80% of fields.
- Secondary: human–LLM κ (human vs Coder A, Coder B2, and the final consensus), reported per field, to calibrate how far the LLM coding in this paper can be trusted.
- Disagreements resolved by adjudication; disputed fields excluded and sensitivity reported.
- Power note: n = 40 gives wide confidence intervals on κ; reliability is a screening threshold, not an estimate.
