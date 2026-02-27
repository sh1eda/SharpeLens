import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

RISK_FREE_RATE = 0.0
TRADING_DAYS = 252
USD_TO_TL = 35.0


def download_data(tickers, years=3):
    end_date = datetime.now()
    start_date = end_date - timedelta(days=years * 365)

    print(
        f"Downloading data for {tickers} from {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}..."
    )

    data = yf.download(tickers, start=start_date, end=end_date, progress=False)

    if data is None or data.empty:
        raise ValueError("No data downloaded. Please check ticker symbols.")

    if isinstance(data.columns, pd.MultiIndex):
        if "Close" in data.columns.get_level_values(0):
            close_data = data["Close"]
        else:
            raise ValueError("Could not find Close price data")
    else:
        close_data = data

    close_data = close_data.dropna()

    if close_data.empty:
        raise ValueError("No data downloaded after removing NaN values.")

    print(f"Downloaded {len(close_data)} trading days of data.\n")
    return close_data


def calculate_returns(data):
    daily_returns = data.pct_change().dropna()
    annualized_returns = daily_returns.mean() * TRADING_DAYS

    return daily_returns, annualized_returns


def calculate_covariance_matrix(daily_returns):
    cov_matrix = daily_returns.cov() * TRADING_DAYS
    return cov_matrix


def calculate_volatilities(daily_returns):
    daily_vol = daily_returns.std()
    annualized_vol = daily_vol * np.sqrt(TRADING_DAYS)
    return annualized_vol


def monte_carlo_simulation(daily_returns, num_portfolios=10000):
    tickers = daily_returns.columns.tolist()
    num_assets = len(tickers)

    daily_mean = daily_returns.mean()
    cov_matrix = daily_returns.cov()

    results = np.zeros((3, num_portfolios))
    weights_record = []

    for i in range(num_portfolios):
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)
        weights_record.append(weights)

        portfolio_return = np.sum(weights * daily_mean) * TRADING_DAYS
        portfolio_std = np.sqrt(
            np.dot(weights.T, np.dot(cov_matrix, weights))
        ) * np.sqrt(TRADING_DAYS)

        sharpe_ratio = (
            (portfolio_return - RISK_FREE_RATE) / portfolio_std
            if portfolio_std > 0
            else 0
        )

        results[0, i] = portfolio_return
        results[1, i] = portfolio_std
        results[2, i] = sharpe_ratio

    return results, weights_record, tickers


def find_optimal_portfolios(results, weights_record, tickers):
    max_sharpe_idx = np.argmax(results[2])
    min_vol_idx = np.argmin(results[1])

    max_sharpe = {
        "return": results[0, max_sharpe_idx],
        "volatility": results[1, max_sharpe_idx],
        "sharpe": results[2, max_sharpe_idx],
        "weights": dict(zip(tickers, weights_record[max_sharpe_idx])),
    }

    min_vol = {
        "return": results[0, min_vol_idx],
        "volatility": results[1, min_vol_idx],
        "sharpe": results[2, min_vol_idx],
        "weights": dict(zip(tickers, weights_record[min_vol_idx])),
    }

    return max_sharpe, min_vol


def smart_rebalancing(
    current_portfolio_value,
    target_weights,
    monthly_investment,
    current_weights,
    current_prices,
):
    tickers = list(target_weights.keys())

    current_values = {
        ticker: current_weights.get(ticker, 0) * current_portfolio_value
        for ticker in tickers
    }
    total_value = current_portfolio_value + monthly_investment

    target_values = {
        ticker: weight * total_value for ticker, weight in target_weights.items()
    }

    rebalance_plan = {}

    for ticker in tickers:
        current_val = current_values.get(ticker, 0)
        target_val = target_values[ticker]
        difference = target_val - current_val
        rebalance_plan[ticker] = difference

    return rebalance_plan, target_values, current_values


def plot_efficient_frontier(results, max_sharpe, min_vol, tickers):
    plt.figure(figsize=(12, 8))

    scatter = plt.scatter(
        results[1, :], results[0, :], c=results[2, :], cmap="viridis", alpha=0.5, s=10
    )

    plt.colorbar(scatter, label="Sharpe Ratio")

    plt.scatter(
        max_sharpe["volatility"],
        max_sharpe["return"],
        c="red",
        marker="*",
        s=500,
        label="Max Sharpe Ratio",
        edgecolors="black",
        linewidths=1.5,
    )

    plt.scatter(
        min_vol["volatility"],
        min_vol["return"],
        c="blue",
        marker="*",
        s=500,
        label="Min Volatility",
        edgecolors="black",
        linewidths=1.5,
    )

    plt.xlabel("Annualized Volatility (Risk)", fontsize=12)
    plt.ylabel("Annualized Return", fontsize=12)
    plt.title("Efficient Frontier - Modern Portfolio Theory", fontsize=14)
    plt.legend(loc="upper left", fontsize=10)
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("efficient_frontier.png", dpi=150)
    plt.close()

    print("Efficient Frontier saved to 'efficient_frontier.png'\n")


def display_results(max_sharpe, min_vol, tickers):
    print("=" * 60)
    print("PORTFOLIO OPTIMIZATION RESULTS")
    print("=" * 60)

    print("\n--- MAXIMUM SHARPE RATIO PORTFOLIO ---")
    print(f"Expected Annual Return: {max_sharpe['return'] * 100:.2f}%")
    print(f"Annualized Volatility:  {max_sharpe['volatility'] * 100:.2f}%")
    print(f"Sharpe Ratio:            {max_sharpe['sharpe']:.4f}")
    print("\nOptimal Weights:")
    for ticker, weight in max_sharpe["weights"].items():
        print(
            f"  {ticker}: {weight * 100:.2f}% ({weight * 100 * USD_TO_TL:.2f} TL per 100 TL)"
        )

    print("\n--- MINIMUM VOLATILITY PORTFOLIO ---")
    print(f"Expected Annual Return: {min_vol['return'] * 100:.2f}%")
    print(f"Annualized Volatility:  {min_vol['volatility'] * 100:.2f}%")
    print(f"Sharpe Ratio:            {min_vol['sharpe']:.4f}")
    print("\nOptimal Weights:")
    for ticker, weight in min_vol["weights"].items():
        print(
            f"  {ticker}: {weight * 100:.2f}% ({weight * 100 * USD_TO_TL:.2f} TL per 100 TL)"
        )

    print("\n" + "=" * 60)


def display_rebalancing_table(
    current_portfolio_value, monthly_investment, max_sharpe, min_vol, current_weights
):
    print("\n" + "=" * 60)
    print("SMART REBALANCING - DOLLAR COST AVERAGING (DCA)")
    print("=" * 60)
    print(f"Current Portfolio Value: {current_portfolio_value:.2f} TL")
    print(f"Monthly Investment:      {monthly_investment:.2f} TL")
    print(
        f"Total After Investment:  {current_portfolio_value + monthly_investment:.2f} TL\n"
    )

    rebalance_plan, target_values, current_values = smart_rebalancing(
        current_portfolio_value,
        max_sharpe["weights"],
        monthly_investment,
        current_weights,
        None,
    )

    print("--- Using Maximum Sharpe Ratio Target Weights ---\n")
    print(
        f"{'Asset':<10} {'Current %':<12} {'Target %':<12} {'Difference':<15} {'Action':<15}"
    )
    print("-" * 65)

    for ticker in max_sharpe["weights"].keys():
        current_pct = current_weights.get(ticker, 0) * 100
        target_pct = max_sharpe["weights"][ticker] * 100
        diff = target_pct - current_pct
        action = "BUY" if diff > 0 else "SELL" if diff < 0 else "HOLD"
        print(
            f"{ticker:<10} {current_pct:>10.2f}% {target_pct:>11.2f}% {diff:>+14.2f}% {action:<15}"
        )

    print("\n--- Currency Distribution (TL) ---\n")
    print(f"{'Asset':<10} {'Current TL':<15} {'Target TL':<15} {'Investment':<15}")
    print("-" * 55)

    total_after = current_portfolio_value + monthly_investment

    for ticker in max_sharpe["weights"].keys():
        curr_tl = current_values.get(ticker, 0)
        targ_tl = target_values[ticker]
        invest = rebalance_plan[ticker]
        print(f"{ticker:<10} {curr_tl:>14.2f} {targ_tl:>14.2f} {invest:>+14.2f}")

    print("\n" + "=" * 60)


def main():
    tickers = ["NVDA", "AAPL", "MSTR"]

    print("\n" + "=" * 60)
    print("PORTFOLIO OPTIMIZATION & MANAGEMENT TOOL")
    print("Using Modern Portfolio Theory (MPT)")
    print("=" * 60 + "\n")

    data = download_data(tickers, years=3)

    daily_returns, annualized_returns = calculate_returns(data)
    cov_matrix = calculate_covariance_matrix(daily_returns)
    volatilities = calculate_volatilities(daily_returns)

    print("--- Statistical Analysis ---\n")
    print("Annualized Returns:")
    for ticker, ret in annualized_returns.items():
        print(f"  {ticker}: {ret * 100:.2f}%")

    print("\nAnnualized Volatilities:")
    for ticker, vol in volatilities.items():
        print(f"  {ticker}: {vol * 100:.2f}%")

    print("\nCovariance Matrix:")
    print(cov_matrix)
    print()

    print("Running Monte Carlo Simulation with 10,000 portfolios...")
    results, weights_record, tickers = monte_carlo_simulation(
        daily_returns, num_portfolios=10000
    )

    max_sharpe, min_vol = find_optimal_portfolios(results, weights_record, tickers)

    plot_efficient_frontier(results, max_sharpe, min_vol, tickers)

    display_results(max_sharpe, min_vol, tickers)

    current_weights = {"NVDA": 0.40, "AAPL": 0.35, "MSTR": 0.25}
    current_portfolio_value = 10000
    monthly_investment = 1000

    display_rebalancing_table(
        current_portfolio_value,
        monthly_investment,
        max_sharpe,
        min_vol,
        current_weights,
    )

    print("\nOptimization complete!")


if __name__ == "__main__":
    main()
