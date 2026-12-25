# SA final-fix guardrail — numeric and citation diff (pre-sa-final-fix -> working tree)

Authorised text removed before comparison: the funding sentence (before 'no specific grant' -> after NSSFC Youth Program 25CSH113), the `[TODO: model version]` marker in the AI statement, and the `(Table S37)` Supplementary pointer added in Results. All other numeric tokens, citation superscript groups, DOIs and URLs must be identical.

| item | before | after | added | removed |
|---|---:|---:|---|---|
| numeric tokens (total) | 1270 | 1270 | none | none |
| citation superscript groups | 40 | 40 | none | none |
| DOIs | 19 | 19 | none | none |
| URLs | 49 | 49 | none | none |
| reference key order identical | | | yes | |

- funding sentence present after edit (NSSFC 25CSH113) and old 'no specific grant' sentence absent: **yes**
- AI statement carries `[TODO: model version]` and the recorded identifier: **yes**

## Changed sentences (word-level diff; expected: declarations + authorised wording only)

- -Detection and repair can govern this supply chain only when they draw on independent data streams.
- +Detection and repair depend on independent data streams for effective governance.
- -First, we code 53 public records of environmental compliance falsification and derive layered unit prices (the fee a supplier charges; the illegal gain a beneficiary earns), the supply-chain stages, repeat offending and the route of detection.
- +First, we code 53 public records of environmental compliance falsification and derive layered unit prices (the fee a supplier charges; recorded illegal gains attributed in the enforcement documents), the supply-chain stages, repeat offending and the route of detection.
- -We separate the fee layer (fees, receipts, contract prices paid to produce a passing record) from the proceeds layer (illegal gains accruing to the beneficiary) and never pool them.
- +We separate the fee layer (fees, receipts, contract prices paid to produce a passing record) from the proceeds layer (recorded illegal gains attributed in the enforcement documents) and never pool them.
- -Public procurement prices environmental monitoring as bundles of unit components — in one 2025 enforcement-monitoring tender ¥126 per indicator, ¥215 per person-day, ¥255 per vehicle — and the only official schedule found with per-vehicle prices is a 2015 provincial upper-limit schedule for vehicle
- +Public procurement prices environmental monitoring as bundles of unit components — in one 2025 enforcement-monitoring tender ¥126 per indicator, ¥215 per person-day, ¥255 per vehicle — and the only official schedule found with per-vehicle prices is a 2015 provincial upper-limit schedule for vehicle
- -The fee layer (fees, receipts, contract prices) and the proceeds layer (illegal gains) are never pooled.
- +The fee layer (fees, receipts, contract prices) and the proceeds layer (recorded illegal gains attributed in the enforcement documents) are never pooled.
- -Institutional review was not required: the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data.
- -**AI use.** AI assistants accessed through the Claude Code command-line interface (model identifier recorded in the session transcripts: deepseek-v4-flash) were used for: coding of the interpretive fields (the codebook, prompts and coder outputs are stored in `coders/`, `data/coding/` and `human_co
- -All outputs were reviewed by the authors and every number quoted in the text is re-computed from stored result files by `pipeline/reproduce_check.py` and `pipeline/sa_check.py`.
- +**Ethics.** Institutional review was not required (institutional self-determination): the study analyses only publicly available documents and publicly available environmental data, involves no human participants and reports no personal data.
- +All retrieval was public, passive and read-only: no account was created, no seller was contacted, and no hidden-service (.onion) host was visited; darknet and Telegram material was limited to public indexes and public previews.
- +Records are described as falsified only where a regulator, procuratorate or court made a finding, and administrative findings are distinguished from criminal convictions.
- +**AI use.** AI assistants accessed through the Claude Code command-line interface (Anthropic) were used for: retrieval and screening support; first-pass coding of the interpretive fields (two coding passes and arbitration performed by separate model contexts; the codebook, prompts and coder outputs
- +Model: large language model assistant, model identifier recorded in the project session transcripts as `deepseek-v4-flash`; the exact model version could not be independently confirmed from the session records — [TODO: model version].
- +The large language models are not authors; all outputs were reviewed by the authors, who take full responsibility for the content.
- +Every number quoted in the text is re-computed from stored result files by `pipeline/reproduce_check.py`, `pipeline/ncities_check.py` and `pipeline/sa_check.py`.
- -This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- +**Funding.** This research was supported by the National Social Science Fund of China, Youth Program (25CSH113).
- -2 | Recorded payments and the supply chain.** (a) Unit payments by evidence layer: fee layer (fees, receipts, contract prices) and proceeds layer (illegal gains), base and expanded points, log scale; the two layers are never pooled.
- +2 | Recorded payments and the supply chain.** (a) Unit payments by evidence layer: fee layer (fees, receipts, contract prices) and proceeds layer (recorded illegal gains), base and expanded points, log scale; the two layers are never pooled.

**RESULT: PASS — no numeric token, citation group, DOI, URL or reference changed outside the authorised declaration text**
