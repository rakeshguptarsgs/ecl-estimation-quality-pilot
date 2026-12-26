# ECL Estimation Quality: Philippine Banks Pilot

Code and data for the pre-registered pilot in Appendix B of: Gupta, R. (2026), *Who Gets Expected Credit Losses Right?* SSRN. https://doi.org/10.2139/ssrn.7682963

Pre-registration (OSF): https://doi.org/10.17605/OSF.IO/VKW6C
Author ORCID: https://orcid.org/0009-0004-9701-6566

## Status
Preliminary pilot. The sample is very small; imprecise estimates are inconclusive and are not evidence of no effect.

## Files
- `pilot_data.xlsx`: bank-level inputs (sheet `data`), data corrections, notes
- `analysis.py`: reproduces the registered and exploratory estimates

## Run
    pip install pandas numpy statsmodels scipy openpyxl
    python analysis.py

## Samples
Primary: 10 universal and commercial banks with 2025 write-offs and recoveries, parent-bank figures, traced to source documents.
Supplementary: 15 banks using gross write-offs. BPI, China Bank, Philtrust and UnionBank values were not re-verified.

## Changes and deviations (December 2026)
- Data corrections made after first estimation are listed in the `corrections` sheet.
- Only P1 of the four registered ABSGAP tests was estimated; P2, P3 and P4 lacked complete data.
- The registered frame is 18 universal and commercial banks; 15 are in the data file and 10 had net write-off data.
- Inclusion rules on audit committee, CFO and FY2024 write-off data were not applied; mergers and restatements were not screened.
- Return on assets and FY2025 provision checks were run. The lender type check was not: it is not defined in the registration and licence class was not verified.
- DBP and Land Bank present restated 2024 comparatives; the effect was not assessed.
- Tone and uncertainty measures were not analysed.
- Analyses not registered are exploratory.

Source reports are published by the respective banks and are not redistributed here.
AI assistance (Claude, Anthropic) was used to check data against source reports and to prepare the code.
