
# Quant Equity Alpha Signal Research & Backtester 

Research and backtesting toolkit for **equity alpha signals**. It loads daily market data (Adj Close + Volume) for a small equity universe, augments with **macro** (VIX, SOFR), engineers cross‑sectional & time‑series features, and evaluates both **classic ML** models and a **deep-learning** ranker (Temporal Convolutional Network, TCN) using **walk‑forward** backtests with realistic trading frictions.

---

## What this project does

* **Feature pipeline**: momentum (1/5/20d), realized volatility, vol spikes, distance to SMAs, sector beta & idiosyncratic returns, correlation to sector, volume surprise, plus macro (VIX, SOFR).
* **Targets**: forward **idiosyncratic** return over H days (stock return minus beta × sector return), or direct forward return.
* **Models**:

  * Linear: Ridge / Lasso / ElasticNet.
  * Margin-based: **LinearSVR**.
  * Trees: RandomForest, ExtraTrees, HistGradientBoosting.
  * **Ensemble**: average of top two out-of-sample performers.
  * **Deep learning**: **TCN ranker** trained with correlation (IC) loss for cross‑sectional ranking.
* **Regimes**: unsupervised market regime detection (KMeans / GMM, walk‑forward fit) + assignment confidence; optional **gating** of trades by regime.
* **Backtesting**: expanding **walk‑forward**, H‑day holding, sleeve averaging, optional vol‑targeting, dispersion gates, and per‑side transaction costs.
* **Evaluation**: IC (Spearman), directional accuracy, MAE, Sharpe, CAGR, annualized vol, max drawdown, rolling metrics, permutation tests for IC.

---

## Data 

Place CSVs under `data/` (or update paths in your notebook/script).

```
./data/
  historical_prices.csv    # Date, AAPL, MSFT, GOOGL, META, NVDA, TSLA, ... (Adj Close)
  vol_data.csv             # Date, AAPL, MSFT, ... (raw volume)
  vix_data.csv             # Date, Close (VIX close), will be renamed -> VIX
  sofr_data.csv            # Effective Date, 30-Day Average SOFR -> SOFR
```

**Schemas**

* `historical_prices.csv`: columns = `Date` (YYYY‑MM‑DD) + one column per ticker of adjusted close.
* `vol_data.csv`: columns = `Date` + matching ticker columns with daily volume.
* `vix_data.csv`: columns = `Date`, `Close`.
* `sofr_data.csv`: columns = `Effective Date`, `30-Day Average SOFR`.

> Tip: All dates are parsed with `parse_dates` and set as the index; VIX aligns to price dates; SOFR is forward‑filled.

---

## Installation

```bash
# 1) create a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) upgrade pip & install deps
python -m pip install --upgrade pip
pip install -r requirements.txt  # or see minimal list below
```

**Minimal dependencies**:

```bash
pip install numpy pandas matplotlib scikit-learn scipy
# Deep learning (CPU build shown; choose a version compatible with your Python):
pip install torch==2.2.2
```

> macOS + Intel: if you later use LightGBM and hit an OpenMP error (`libomp.dylib`), install `brew install libomp` and export the suggested flags.

---

## Quickstart (end‑to‑end)

1. **Load data & build features/labels**

   * See the notebook(s) or scripts: they load `historical_prices.csv`, `vol_data.csv`, `vix_data.csv`, `sofr_data.csv`, then compute sector proxy, 60‑day rolling beta, idiosyncratic forward H‑day return, and feature set.

2. **Classical ML baselines**

   * Train Ridge/Lasso/ElasticNet/LinearSVR/trees and evaluate Out‑of‑Sample (OOS) with `TimeSeriesSplit` and an expanding **walk‑forward** split.
   * Metrics: **IC**, **Directional Accuracy**, **MAE**.

3. **Ensemble**

   * Average the top two OOS models to improve stability.

4. **Deep learning (TCN ranker)**

   * Build sequences of length `LOOKBACK` per ticker.
   * Train a TCN with **correlation (IC) loss** on **cross‑sections per day**.
   * Run a walk‑forward rank backtest: rebalance every `STEP` days, hold `H` days, long‑only top‑K, with **dispersion gate** and costs.

5. **Regimes**

   * Fit KMeans/GMM **walk‑forward** on regime features (VIX, choppiness, trend/breadth, drawdown, etc.).
   * Gate trades to high‑confidence, historically profitable regimes.

6. **Review results**

   * Equity curve (net of costs), rolling 120‑day IC, per‑year stats, permutation test p‑value for IC.

---

## Key configuration knobs

These appear at the top of the scripts (and are echoed in the README):

* `H` (days): forward horizon & holding period (e.g., 5, 10, 20).
* `STEP` (days): rebalance frequency.
* `LOOKBACK` (days): sequence length to feed the TCN.
* `TOP_K`, `BOT_K`: long‑only vs long/short.
* `SIDE_BPS`: per‑side transaction cost in bps.
* `DISP_QTL`: dispersion gating threshold (e.g., 0.7 keeps top 30% spread days).
* `MIN_TRAIN_D`: warm‑up days before first model fit.
* TCN hyper‑params: channels, kernel size, dropout, LR, weight decay, epochs, patience.

---

## Repo structure 
```
quant-signal-backtester/
├─ data/                     # your CSVs (git-ignored for large files)
├─ notebooks/
│   ├─ signal_engin_dl.ipynb
│   ├─ signal_engin_ml.ipynb
│   ├─ signal_engin_linear.ipynb
│   └─ tcn_ranker_report.md
├─ data_script/
│   ├─ sofr_data.py           
│   ├─ vix_data.py            
│   ├─ vol_data.py           
│   └─ yahoo_data.py           
├─ requirements.txt
├─ tcn_ranker_report.md      # auto-generated short report
└─ README.md
```

---

## Metrics

* **IC (Spearman)**: cross‑sectional rank correlation between predictions and realized (idio) forward returns.
* **Directional Accuracy**: % of correct up/down calls.
* **MAE**: mean absolute error.
* **Sharpe (net)**, **CAGR**, **Ann. Vol**, **Max DD** for portfolio P\&L with transaction costs.
* **Rolling IC** and **Yearly** breakdowns.
* **Permutation test** p‑value for per‑day IC (robustness check).

---

## Regime detection

* Unsupervised clustering (KMeans/GMM) on regime features such as VIX, choppiness (vol ratios), distance to moving averages, drawdown, breadth.
* **Walk‑forward** fitting to avoid look‑ahead; compute **assignment confidence** from GMM soft probabilities (entropy).
* **Gate** trades to regimes where IC and P\&L have been persistently positive.

---

## Roadmap that I intend to expand to

* Expand universe (≥30 names) to strengthen cross‑section signal and reduce turnover concentration.
* Add alternative data / richer factors: overnight/Intraday ranges, realized skew/kurtosis, options‑implied metrics, news/sentiment.
* Try transformer‑style rankers (cross‑section attention) and multi‑task heads.
* Add **vol targeting** and position caps per name.
* Export clean **figures** and a longer **report** artifact.

---

## Troubleshooting

* **LightGBM libomp on macOS (Intel)**: `brew install libomp` then export the suggested `LDFLAGS/CPPFLAGS`.
* **PyTorch install**: choose a version compatible with your Python (e.g., `torch==2.2.2` for Python 3.11 at time of writing).
* **NaNs**: the pipeline drops rows with `inf/NaN`—if your data are sparse, check date alignment and forward‑fill logic for SOFR.
---

## Acknowledgments

The project draws on common quant research practices (cross‑sectional IC targeting, walk‑forward backtests, regime gating) and deep‑learning ideas for time‑series.
