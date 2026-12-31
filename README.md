# Financial Statement Depreciation & Cash Flow Engine

Automated Python model built from **Financial Accounting (ACTG 1P01)** principles using 100% synthetic data (*NorthStar Retail Corp.*).

## What This Model Automates
- **Multi-Method Depreciation:** Straight-Line (SL), Units-of-Production (UoP), and Double-Declining Balance (DDB).
- **Journal Entry Generation:** Year-end depreciation adjusting entries and mid-year disposal gain/loss calculations.
- **Indirect Cash Flow Reconciliation:** Total non-cash depreciation add-back for Operating Activities.

## Quick Start
```bash
python src/depreciation_engine.py
```

*Disclaimer: All figures and company names are 100% synthetic for educational and portfolio demonstration.*

## Visual Output & Verification (ACTG 1P01 Financial Accounting Engine (SL, DDB, UoP, Partial-Year & Disposal JEs))
![Chart](depreciation_comparison.png)

```bash
pip install numpy scipy matplotlib pytest
pytest -v
```
