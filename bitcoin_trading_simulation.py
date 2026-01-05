import numpy as np
import pandas as pd

# Parameters
initial_price = 50000  # Initial Bitcoin price
days = 60
volatility = 0.02  # Daily volatility
initial_cash = 100000
btc_balance = 0

# Generate synthetic Bitcoin price data
np.random.seed(42)
price_changes = np.random.normal(0, volatility, days)
prices = initial_price * np.cumprod(1 + price_changes)
date_range = pd.to_datetime(pd.date_range(start='2023-01-01', periods=days))
data = pd.DataFrame({'Date': date_range, 'Price': prices})
data.set_index('Date', inplace=True)

# Calculate moving averages
data['7-day MA'] = data['Price'].rolling(window=7).mean()
data['30-day MA'] = data['Price'].rolling(window=30).mean()

# Trading algorithm
data['Signal'] = 0
data.loc[data.index[7:], 'Signal'] = np.where(data['7-day MA'].iloc[7:] > data['30-day MA'].iloc[7:], 1, 0)
data['Position'] = data['Signal'].diff()

# Print daily ledger
print("------ Daily Trading Ledger ------")
for index, row in data.iterrows():
    if row['Position'] == 1:
        btc_to_buy = initial_cash / row['Price']
        btc_balance += btc_to_buy
        initial_cash = 0
        print(f"{index.date()}: Buy {btc_to_buy:.6f} BTC at ${row['Price']:.2f}")
    elif row['Position'] == -1 and btc_balance > 0:
        cash_to_receive = btc_balance * row['Price']
        print(f"{index.date()}: Sell {btc_balance:.6f} BTC at ${row['Price']:.2f}")
        initial_cash += cash_to_receive
        btc_balance = 0

# Final portfolio performance
final_portfolio_value = initial_cash + btc_balance * data['Price'][-1]
print("\n------ Final Portfolio Performance ------")
print(f"Final Portfolio Value: ${final_portfolio_value:.2f}")
