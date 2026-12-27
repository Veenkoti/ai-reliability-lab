# AI Reliability Lab · When true is worth one rupee

A trade earns ₹10 before ₹9 in fees. Should a grader accept `[10, true, "profit"]`? The original Python grader did. Python compares True equal to 1 and False equal to 0. The trade arithmetic was correct, but the response used a Boolean where a rupee amount was required.

The revised grader validates the structured response before checking its arithmetic. The original eight cases and grader remain in [review.py](review.py) for comparison. This is an independent, AI-assisted software exercise using synthetic data.

## Regression results

| Check | Original | Strict |
|---|---:|---:|
| Correct labels on 48 well-formed responses | 48 | 48 |
| Malformed responses accepted as correct, out of 48 | 6 | 0 |
| Malformed responses rejected for the wrong reason | 42 | 0 |
| Malformed responses labelled INVALID | 0 | 48 |

These 96 cases come from **12 synthetic trades with eight variants each**. They are dependent examples designed to reveal specific errors. The original four-label grader had no INVALID label. The fair comparison is false approvals and preservation of valid behaviour. Additional unit tests cover malformed response shapes. No production system, human reviewer or live model was scored. No claim of generalisation.

## Reproduce locally
Download the repository and open a terminal in the extracted folder. Python 3.9+ only.

```sh
python3 -m unittest -v
python3 pilot.py
```

The second command prints a confusion matrix for each grader. Rows are reference labels, columns are predictions. Hand-specified trade outcomes and deterministic mutations define the key separately from the scoring function. The key still needs independent review. The trial uses whole rupees and 10 units per trade. It excludes real market records, free text and partial fills.

## Run a blind pilot
1. Download [reviewer.html](reviewer.html) and open it locally. Give reviewers only that file. Each reviewer chooses a different order, A or B. The page includes the rules and cases without the answer key. Do not give reviewers the code or this README before their first pass.
2. Work independently. Export progress before closing the page. Reopen the file and import a saved CSV to continue. No account, network connection or personal identifiers required.
3. Save completed files as a.csv and b.csv in the project folder. Run `python3 pilot.py a.csv b.csv`. The script rejects incomplete, duplicate or unknown labels. It reports agreement, Cohen's kappa and disagreements. Kappa is undefined if both reviewers give the same single label throughout.
4. Record each contested ID, both rationales, final decision and any instruction change. Check shared mistakes against the key. Have a separate reviewer adjudicate disputed reference answers. Re-score affected cases after correcting an error and publish the version change. Use new cases for the next round.

Keep reviewer files private. Ask permission before sharing aggregate results. Identical ratings do not guarantee correctness. Rare categories and the artificial class mix can affect agreement.

## Design challenge
What happens if a valid data source starts reporting ₹1.50? Specify the unit, rounding rule and treatment of legacy records. Write a failing test before changing the contract. Preserve the distinction between missing fees and zero fees.

## Verification status
The Python tests and comparison script were run locally. The reviewer page passed simulated navigation and CSV import checks. Browser rendering and download behaviour still need an end-to-end check.
