# pylint: disable=missing-docstring

aapl = [ 10, 154.12 ]
goog = [  2, 812.56 ]
tsla = [ 12, 342.12 ]
fb   = [ 18, 209.0  ]

portfolio = [ aapl, goog, tsla, fb ]

# number of Facebook stocks in that portfolio?
fb_stocks_count = portfolio[3][0]


#            AAPL     GOOG    TSLA      FB
market = [ 198.84, 1217.93, 267.66, 179.06 ]

total_pnl = 0

# Loop through each stock in the portfolio
for i, stock in enumerate(portfolio):
    volume = stock[0]
    strike_price = stock[1]
    market_price = market[i] # Use the index 'i' to find the corresponding market price
    
    # Formula: (Current Price - Purchase Price) * Number of stocks
    pnl = (market_price - strike_price) * volume
    total_pnl += pnl

print(f"Total Portfolio P&L: {round(total_pnl, 2)}")

# --- Answers to 'Some questions' ---

# 1. Is a nested list a good approach?
# No, because accessing data via indexes like stock[1] is not readable.
# It is hard to remember what each index represents.

# 2. Link between portfolio and market?
# Both lists depend on a strict identical order. 
# It is not realistic: if one list is modified, the whole calculation becomes wrong.

# 3. How to improve using only lists?
# We could include the ticker name inside each sub-list: 
# e.g., ['AAPL', 10, 154.12] to keep all stock data together.

# 4. What type should we introduce?
# We should use Dictionaries (dict) to store data as key-value pairs 
# for better clarity and resilience.