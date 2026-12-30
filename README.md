# Who makes the call list?

![Cumulative gains across contact budgets](figure.svg)

A campaign can contact one fifth of the held-out records. Which ranking captures the most observed subscribers?

| Strategy | Captured out of 948 | Lift over expected random |
|---|---:|---:|
| Random expectation | 189.53 | 1.00× |
| Depth-five tree | 403 | 2.13× |
| Logistic regression | 418 | 2.21× |

The linear model found 15 more subscribers in the same 1,647 slots. This is a single retrospective comparison. It does not establish incremental subscriptions or profit from contacting anyone.

## Two different campaign tests

This benchmark uses 1,647 places from a shuffled holdout of 8,238. The original coursework used a separate 4,964-record test set and applied its 20% limit within each block, giving 985 places. In that experiment, prioritising previous campaign successes captured an estimated 643 subscribers versus 557 for the tree. The samples, ranking rules and treatment of ties differ. Compare methods within each experiment.

The SHA-256 of the semicolon-delimited CSV used for this benchmark is `74adfc578bf77a7ff4bb1ba4a9f8709d9e3c6907342959c2c8416847e0afb4d8`.

## Method

Shuffle 41,188 records deterministically, reserve 8,238 and fit all transforms on the remainder. Use prior campaign history and selected application characteristics. Exclude call duration and current campaign counts. Ties follow the seeded shuffled order. Check [metrics](results.json) for average precision. A deployment study would need customer-level and time-separated validation, consent and treatment-effect evidence.

## What changes with the budget?

At 823 contacts both models capture 309 subscribers. At 1,647 the logistic model leads by 15. The [budget grid](diagnostics.json) covers 5% through 100% in five-point steps, rounding each contact count down. Each model ranks the same holdout once. This measures capture under a contact constraint. Estimating profit would require costs and incremental responses.

The chart can be regenerated without private records. Install the optional plotting dependency with `python -m pip install matplotlib==3.10.8` and run `python figure.py` from the repository root.

With the original input, replace `study.py` in the run command below with `diagnose.py` to reproduce [the supplementary results](diagnostics.json). The script checks the main metrics before printing the aggregates.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python study.py /path/to/bank-additional-full.csv
```

## Provenance and scope

New benchmark based on a bank marketing assignment. Data from [Moro, Rita and Cortez, UCI Bank Marketing](https://doi.org/10.24432/C5K306), CC BY 4.0. Extract the semicolon-delimited bank-additional-full.csv from the additional archive. This variant uses a fixed contact budget and different validation from the original assignment.
