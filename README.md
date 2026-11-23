ECL Estimation Quality: Philippine Banks Pilot

Code and data template for the pre-registered pilot in Appendix B of:

Who Gets Expected Credit Losses Right? Estimation Quality, Auditors and Governance in Emerging-Market Lenders. A research design and pre-analysis plan. Rakesh Gupta, Independent Researcher. Working paper, 2026.

Paper (SSRN): https://doi.org/10.2139/ssrn.7682963
Pre-registration (OSF): https://doi.org/10.17605/OSF.IO/VKW6C
Author ORCID: https://orcid.org/0009-0004-9701-6566
Status

This is a feasibility pilot. No results are reported yet. Pilot results will be reported as preliminary. If the estimates are imprecise, they will be described as inconclusive and not as evidence of no effect.

What the pilot does

The pilot checks the measurement approach and data pipeline of the main study before the full design is run. It uses Philippine universal and commercial banks that report under PFRS 9 and publish audited annual reports for FY2024 and FY2025 (expected 15 to 25 banks). It is not part of the confirmatory tests H1 to H5 in the main paper.

Measures (one observation per bank)
Variable	Definition
ALLOW	FY2024 closing loan loss allowance divided by FY2024 closing gross loans
NCL	FY2025 net write-offs (write-offs less recoveries) divided by FY2024 closing gross loans
GAP	ALLOW minus NCL. Positive values indicate over-provisioning
ABSGAP	Absolute value of GAP (unsigned gap)
Predictors (FY2024)
BIG4: Big Four network affiliation of the external auditor
ACQ: audit committee effectiveness index
CFO: CFO influence index
SPECIFICITY: share of numerals, named scenarios and quantified overlays in the credit-risk and ECL disclosures

Controls: natural log of total assets and the NPL ratio. Tone and uncertainty language are secondary measures.

Models
Model 0 (backtest): NCL on ALLOW, to check whether allowances predict later losses.
P1 to P4: each regresses the outcome on one predictor plus the two controls, by OLS with HC3 robust standard errors.
Test	Predictor	Outcome	Predicted sign
P1	BIG4	ABSGAP	Negative
P2	ACQ	ABSGAP	Negative
P3	CFO	GAP	Two-sided
P4	SPECIFICITY	ABSGAP	Negative

P1 to P4 form one family and are adjusted with the Holm procedure. All other combinations, tone, uncertainty and robustness checks are labelled exploratory. Audit by the Commission on Audit is coded as non-Big Four, and a robustness check excludes those banks.

Data

Data are hand-collected from audited annual reports and, where an item is not disclosed there, from regulatory reports. Every value is recorded with its source page. No confidential or entity-specific data from any employer are used.

Disclosure of prior observation: before registration, FY2025 data for 13 Philippine banks (gross loans, loan loss allowance, gross non-performing loans, auditor and Big Four status) were examined descriptively to test the data pipeline. The registered outcomes had not been computed and none of the registered models had been estimated.

Repository contents

Add or edit this list to match the files in the repository.

README.md: this file
Python code for data cleaning and the pilot models
Data template (one row per bank, with a source page column)
How to cite

Gupta, R. (2026). Who gets expected credit losses right? Estimation quality, auditors and governance in emerging-market lenders: A research design and pre-analysis plan. SSRN. https://doi.org/10.2139/ssrn.7682963

Changes

Each later version of the paper and this repository will state what changed. Any analysis not listed above is labelled exploratory.
