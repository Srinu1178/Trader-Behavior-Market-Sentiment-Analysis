# Trader Behavior & Market Sentiment Analysis

## Project Overview
This project explores the correlation between retail trader performance (using Hyperliquid historical data) and Bitcoin market sentiment (Fear & Greed Index). By analyzing over 100,000 trades, we uncover how emotional market states influence profitability, win rates, and position sizing.

## Data Sources
1.  **Bitcoin Market Sentiment:** Daily classification (Fear, Greed, Neutral, etc.) from 2018 to 2025.
2.  **Hyperliquid Trader Data:** Historical trade executions including PnL, Size (USD), and timestamps from 2023 to 2025.

## Methodology
* **Data Synchronization:** Trade timestamps (IST) were normalized to UTC dates to align with the daily Fear & Greed index.
* **Metric Calculation:**
    * *Win Rate:* Percentage of trades with `Closed PnL > 0`.
    * *Efficiency:* Average PnL per trade.
    * *Conviction:* Average Position Size (USD) per trade.
* **Segmentation:** Trades were grouped by sentiment category (Extreme Fear, Fear, Neutral, Greed, Extreme Greed) to detect behavioral variances.

## Key Insights & Hidden Patterns

### 1. The "Buy the Fear" Conviction
While win rates are high across the board, traders show the highest **conviction** during **Fear** periods.
* **Finding:** The average position size is highest during "Fear" (~$7,800) compared to "Extreme Greed" (~$3,100).
* **Implication:** Traders are comfortably deploying more capital when the market is fearful, likely capitalizing on mean reversion or "dip buying" opportunities.

### 2. Efficiency in Euphoria
Traders are most efficient during market euphoria.
* **Finding:** The highest **Average PnL per trade ($130.20)** occurs during **Extreme Greed**.
* **Finding:** The **Win Rate** also peaks during Extreme Greed at **~89%**.
* **Implication:** Momentum strategies work exceptionally well for this trader cohort during strong bull runs, despite smaller position sizes.

### 3. Volume vs. Value
* **Total Profit:** The highest *cumulative* profit ($3.35M) was generated during "Fear", driven by larger position sizes and higher trade frequency (~29k trades), rather than pure efficiency.

## Visualizations
The analysis generates a composite chart `trader_behavior_insights.png` covering:
* Win Rate consistency across sentiments.
* Average PnL spikes during Extreme Greed.
* Position Size contraction as the market moves from Fear to Greed.

## How to Run
1.  Place `fear_greed_index.csv` and `historical_data.csv` in the root folder.
2.  Run the script: `python analysis.py`