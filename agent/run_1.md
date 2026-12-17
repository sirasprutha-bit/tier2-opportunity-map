# Guided run (specification and grounding pack pasted first)

**Assistant used:** Gemini (free tier)
**Date:** 18 December 2026

## My message (sent in a new chat, exactly as typed)

The full text of `agent/agent_spec.md`, then the full text of `agent/grounding_pack.md`, pasted unchanged, followed by this question:

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Assistant's reply (verbatim)

The brand should shortlist ten Tier-2 districts across 5 states from the 107-district pool, of which 6 districts (1225, 1130, 1150, 1146, 1123, and 1148) are stable under all four weightings and 4 districts (1210, 1125, 1142, and 1167) are borderline.

| district_id | name | state | score | stable or borderline |
| --- | --- | --- | --- | --- |
| 1225 | Jainagar | West Bengal | 1.9207 | Stable |
| 1130 | Jaigarh | Tamil Nadu | 1.5845 | Stable |
| 1150 | Surnagar | Kerala | 1.5521 | Stable |
| 1146 | Shivgarh | Kerala | 1.3984 | Stable |
| 1123 | Devora | Tamil Nadu | 1.2279 | Stable |
| 1148 | Devganj | Kerala | 1.1946 | Stable |
| 1210 | Bhaur | Odisha | 1.0724 | Borderline |
| 1125 | Lakpally | Tamil Nadu | 1.0523 | Borderline |
| 1142 | Laknagar | Kerala | 0.9229 | Borderline |
| 1167 | Ramwada | Punjab | 0.8868 | Borderline |

* **Weights are a judgement, not a finding:** The base score weights (0.40 growth, 0.30 literacy, 0.30 internet) are leadership's choice rather than a result of the data. Under alternative weightings, 9 of 10 districts remain under the growth and literacy sets, and 7 of 10 remain under the digital set; borderline districts (1210, 1125, 1142, 1167) should be treated as second-wave candidates requiring a field check first.
* **Small rank-10 cut-off gap:** The 10th-ranked district (0.8868) and the 11th-ranked district (0.7915) differ by only 0.8868 − 0.7915 = 0.0953, so the cut-off is not a sharp line.
* **Data limits and no causal claims:** Per-capita income (Tier-2 mean INR 85,338.1682) received no weight because its correlation with internet use is 0.8077, and 14 of 246 internet values were blank and filled with the mean. Correlation does not prove causation for sales or launch success—cause unknown.
