# Codebook C — blind arbitration

You are the third coder. You are given (i) the record packet, and (ii) two candidate codings for a single disputed field (labels only, no coder identity). Decide which candidate is better supported by the packet text, or mark `disputed` if neither is supportable.

Rules:
- Read the packet first. Quote the shortest clause that decides the field.
- If the two candidates are both defensible under the codebook definitions (e.g. an ambiguity between `brokerage` and `full_chain`), choose the one whose definition matches the central actor of the record and say why in ≤25 words.
- If the text supports neither candidate, output `"disputed": true` and the value you would choose if forced.
- Output JSON: `{"record_id":..., "field":..., "choice": <one of the two candidates>, "disputed": false, "reason": "..."}`.
