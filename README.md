# ReCAP | Results preview

Selective visual rechecking for tomato maturity classification with a local vision-language model.

**Status: manuscript under review.** This preview shares aggregate counts for the natural-image evaluation with Qwen3-VL-2B. The full experimental release is planned after acceptance. Results may change during review.

## Check the arithmetic

Run `python summary.py` with Python 3.10 or later. No external packages, model weights or image downloads are needed. The script aggregates [four source-level rows](counts.csv). Individual predictions and training code are reserved for the full release.

| Source | Cases | Selective correct | Always recheck correct | Selective / always calls |
|---|---:|---:|---:|---:|
| AgRob held-out | 96 | 95 | 94 | 116 / 192 |
| Laboro | 164 | 157 | 158 | 268 / 328 |
| Egypt market | 773 | 699 | 699 | 773 / 1,546 |
| OpenField-BD | 760 | 723 | 723 | 1,468 / 1,520 |
| **Total** | **1,793** | **1,674** | **1,674** | **2,625 / 3,586** |

When an initial grade is required, selective rechecking used **26.8% fewer calls** than rechecking every crop. Both policies scored **93.36%** across these cases. Identical totals do not establish statistical equivalence. The Egyptian market panels account for 773 of the 961 saved calls.

Each case contributes one initial call. The selective policy adds one call for each chosen recheck. Always rechecking adds one for every case and takes the restored answer. A restore-first system reaches the same 1,674 correct with 1,793 calls. Original-only inference gets 1,678 correct with 1,793 calls. These are effective policy counts on recorded predictions. GPU energy and latency require separate measurements.

## Data sources

[AgRobTomato](https://doi.org/10.5281/zenodo.5596799) · [LaboroTomato](https://github.com/laboroai/LaboroTomato) · [Egyptian market tomatoes](https://doi.org/10.17632/x4s2jz55dx.1) · [OpenField-BD](https://doi.org/10.5281/zenodo.20176021)

Only natural images enter these totals. The two Egyptian panels share one collection. Each case has equal weight, and multiple crops may come from one photograph.
