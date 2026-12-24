# Word-count report, Round 6

Date: 2026-12-24. Method: whitespace-delimited tokens of each section in `manuscript_ns/manuscript_ns.md` after removing `<sup>...</sup>` citation tags and markdown heading markers (the same counter as `pipeline/frozen_facts.py`, which also produced `wordcount_before.json` at tag `pre-round6-edit` and `wordcount_after.json` after the Round-6 edits).

| section | before | after | change | change % |
|---|---:|---:|---:|---:|
| Abstract (limit 150) | 142 | 147 | +5 | +3.5% |
| Introduction | 490 | 443 | -47 | -9.6% |
| Results | 1933 | 1744 | -189 | -9.8% |
| Discussion | 569 | 505 | -64 | -11.2% |
| Limitations | 497 | 426 | -71 | -14.3% |
| Main text: Introduction + Results + Discussion | 2992 | 2692 | -300 | -10.0% |
| Main text: Introduction to end of Limitations | 3489 | 3118 | -371 | -10.6% |
| Methods (not part of the main-text limit) | 4394 | 4438 | +44 | +1.0% |

## Checks

- Abstract: 147 words (limit 150): PASS.
- Main text (Introduction + Results + Discussion, the section the editing brief compressed): 2992 -> 2692 words, a reduction of 10.0% (target 10-15%): PASS.
- Main text to end of Limitations: 3489 -> 3118 words, a reduction of 10.6%: PASS.
- Methods: 4394 -> 4438 words (+1.0%): two reserved-DOI clauses and the moved adjacent-configurations sentence were added; Methods is not part of the main-text limit.
- The builder (`manuscript_ns_build.py`) prints 3,124 words for Introduction to end of Limitations on the same text, 6 more than this report (3,118), because it also counts section heading words; no relative comparison uses the builder count.

