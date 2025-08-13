
# Deep Cross-Sectional Ranker (TCN + Corr Loss)

**Universe**: 6 names  
**H, STEP, LOOKBACK**: 20, 10, 60  
**Gate**: dispersion >= 70th rolling percentile  
**Costs**: 5.0 bps/side

## Summary (Net of Costs)
- **TCN**: SR 1.03, AnnRet 10.76%, AnnVol 10.46%
- **CS Momentum (20d)**: SR 0.00, AnnRet 0.00%
- **Ridge Ranker**: SR 0.81, AnnRet 22.99%

## Statistical Diagnostics
- Per-day IC mean = 0.0249, t-stat = 1.36
- Permutation test (n=200) p-value = 1.0000

## Per-Year (TCN)
        mean     std  count  AnnRet  AnnVol      IR
year                                               
2020  0.0000  0.0000    174  0.0000  0.0000     NaN
2021  0.0000  0.0000    252  0.0000  0.0000     NaN
2022  0.0001  0.0043    251  0.0208  0.0686  0.3024
2023  0.0013  0.0103    250  0.3308  0.1637  2.0204
2024  0.0006  0.0090    232  0.1587  0.1433  1.1075

## Notes
- Corr-loss optimizes rank correlation per day and pairs well with dispersion gating and longer horizon (H=20).
- On small universes, keep **long-only** and use strong gates. The biggest improvement will come from **expanding the universe** (30–100 names).
