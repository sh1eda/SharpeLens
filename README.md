# 🚀 SharpeLens
### Modern Portfolio Theory meets Python-driven Data Science

**QuantPort-Optimizer** is a quantitative finance tool designed to build, simulate, and optimize investment portfolios using the **Modern Portfolio Theory (MPT)**. Focusing on high-volatility assets like **NVDA, AAPL, and MSTR**, this tool helps investors find the "Sweet Spot" between risk and return.

---

## 💡 Key Features
* **Monte Carlo Simulations:** Generates 10,000+ random portfolio weight combinations to map the **Efficient Frontier**.
* **Sharpe Ratio Optimization:** Automatically identifies the "Maximum Sharpe Ratio" portfolio for the best risk-adjusted returns.
* **Risk Mitigation:** Finds the "Minimum Volatility" point for conservative investors.
* **Smart DCA & Rebalancing:** Calculates how to distribute monthly investments (DCA) to maintain target portfolio weights.
* **Real-time Data:** Integrated with `yfinance` to fetch live market data from Yahoo Finance.

---

## 🧬 The Mathematics Behind It
The core of this project relies on the **Sharpe Ratio**, which measures the performance of an investment compared to a risk-free asset, after adjusting for its risk:

$$S_p = \frac{R_p - R_f}{\sigma_p}$$

Where:
* $R_p$: Expected portfolio return
* $R_f$: Risk-free rate of return
* $\sigma_p$: Standard deviation of the portfolio's excess return (volatility)

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Data Analysis:** `pandas`, `numpy`
* **Visualization:** `matplotlib`, `plotly`
* **Finance API:** `yfinance`

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/sh1eda/SharpeLens.git
cd SharpeLens
```

### 2. Create a virtual environment

#### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows (Command Prompt)
```cmd
python -m venv venv
venv\Scripts\activate
```

#### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## 📖 Usage

Run the portfolio optimizer:
```bash
python portfolio_optimizer.py
```

The tool will:
1. Download 3 years of historical data for NVDA, AAPL, and MSTR
2. Perform Monte Carlo simulation with 10,000 portfolios
3. Calculate the Efficient Frontier
4. Display Maximum Sharpe Ratio and Minimum Volatility portfolios
5. Generate a visualization saved as `efficient_frontier.png`
6. Show DCA rebalancing recommendations

To customize the portfolio, edit the `tickers` list in the `main()` function:
```python
tickers = ["NVDA", "AAPL", "MSTR"] 
```

---


## ⚠️ Disclaimer & Warnings

### Educational Purpose Only
This project is provided for **educational and informational purposes only**. It is NOT intended as financial advice, investment recommendations, or a substitute for professional financial planning.

### Financial Market Warnings
- **Past Performance Does Not Guarantee Future Results:** Historical data and backtesting do not predict future returns.
- **Market Risk:** All investments carry risk, including the potential loss of principal. High-volatility assets like NVDA, AAPL, and MSTR can experience significant price swings.
- **Model Limitations:** Modern Portfolio Theory (MPT) relies on assumptions that may not hold in real markets (e.g., normally distributed returns, stable correlations).
- **No Professional Advice:** This tool does not consider your personal financial situation, tax implications, or risk tolerance. Consult a licensed financial advisor before making investment decisions.
- **Use at Your Own Risk:** The authors assume no liability for any financial losses resulting from the use of this tool.

**By using SharpeLens, you acknowledge that you understand these risks and agree to use it responsibly.**