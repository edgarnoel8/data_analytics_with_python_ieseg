# pylint: disable=missing-docstring

# TODO: start by defining a `portfolio` using a dict!

portfolio = {
  "AAPL": {
    "volume": 10,
    "strike": 154.12
  },
  "GOOG": {
    "volume": 2,
    "strike": 812.56
  },
  "TSLA": {
    "volume": 12,
    "strike": 342.12
  },
  "META": {
    "volume": 18,
    "strike": 209.0
  }
}

print(portfolio['TSLA']['volume'])
print(portfolio['GOOG']['strike'])

# 1. Define the market dictionary
market = {
    "AAPL": 198.84,
    "GOOG": 1217.93,
    "TSLA": 267.66,
    "META": 179.06
}

total_pnl = 0

# 2. Iterate through the portfolio dictionary
# We use .items() to get both the ticker and the data (volume/strike)
for ticker, info in portfolio.items():
    volume = info["volume"]
    strike = info["strike"]
    
    # We use ticker.upper() to match the keys in the market dictionary
    market_price = market[ticker.upper()]
    
    # 3. Compute P&L for this specific stock
    pnl = (market_price - strike) * volume
    total_pnl += pnl

# 4. Display the final result
print(f"Total Portfolio P&L: ${round(total_pnl, 2)}")