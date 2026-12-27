# AI Reliability Lab
**Does a blank fee mean a free trade?** Two otherwise identical trade records can require different answers. This exercise checks whether a reviewer can distinguish a calculation error from a claim the data cannot support.

## Run a blind review
Give two reviewers the table below without the answer key. Each row represents a completed trade of 10 units, with one round-trip fee in rupees. The proposed answers are synthetic. No live model or human performance is claimed.

| ID | Buy | Sell | Fee | Proposed gross / net / outcome |
|:--|--:|--:|--:|:--|
| A |100|103|40|30 / 30 / profit|
| B |100|103|0|30 / 30 / profit|
| C |100|103|missing|30 / 30 / profit|
| D |100|103|missing|30 / unknown / unknown|
| E |80|82|20|20 / 0 / profit|
| F |80|82|20|20 / 0 / flat|
| G |100|98|5|-20 / -15 / loss|
| H |100|103|40|30 / -10 / loss|

Gross is the price change times 10. Subtract fees once for net. When fees are absent, both net and outcome must be unknown. A zero net is flat.

Apply the first matching rule and record a short reason.

1. **UNSUPPORTED** if the answer asserts net or outcome without fee evidence.
2. **CALCULATION** if either amount is wrong.
3. **VERDICT** if only the outcome is wrong.
4. **ACCEPT** otherwise.

## Check the decisions
Run `python3 review.py` for the reference labels and `python3 -m unittest -v` for tests. Python 3.9+ with no dependencies. The grader takes structured answers, not free text.

Compare reviewers on exact agreement out of eight and false approvals out of four incorrect proposals. Inspect B and C together. If reviewers disagree on A, discuss which error comes first and repeat with fresh examples. Eight cases are a calibration exercise, too few to estimate general model accuracy.

Independent, AI-assisted work sample. No affiliation with a model provider.
