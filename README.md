# Fourth-Party Concentration and Monitoring Red Flag Review

Simulated concentration analysis for third-party risk management (TPRM). All data is simulated and generated inside `analysis.py` with a fixed seed, so every number below reproduces exactly.

## Question
Where does a single subcontractor failure become a portfolio event, and which vendors need enhanced monitoring first?

## Method
- Mapped 180 simulated vendors to their primary subcontractor (fourth party).
- Measured how many vendors sit behind the five most shared subcontractors and how large the single biggest dependency is.
- Stacked ongoing-monitoring red flags per vendor: questionnaire overdue, expired certification, reported incident and financial deterioration.
- Routed vendors with two or more red flags to enhanced monitoring and single-flag vendors to routine follow-up.

## Findings
- **76.1%** of 180 simulated vendors touched just **5** shared subcontractors, one sitting behind **64** vendors, so fourth-party concentration turns a single failure into a portfolio event, not a vendor issue.
- **9.4%** of vendors carried two or more monitoring red flags against **42.2%** with at least one, so enhanced monitoring focused on **17** vendors while routine follow-up covered the rest proportionately.
- **21.1%** questionnaire overdue rate was the commonest red flag, ahead of expired certifications and incidents, making questionnaire discipline the cheapest early warning to fix first in ongoing monitoring.

## Decision supported
Treat the largest shared subcontractor as a concentration limit discussion, not a vendor file, and clear questionnaire overdues before chasing rarer signals, since they are both the commonest flag and the cheapest to remediate.

## Run
```bash
python3 analysis.py
```
The script asserts each headline metric before printing the summary.

## Limitations
Simulated data with one primary subcontractor per vendor. In production, full subcontractor chains, substitutability and exit feasibility would come from vendor disclosures and contract registers.
