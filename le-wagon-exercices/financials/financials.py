# pylint: disable=missing-docstring

# TODO: 1st exercise: Define the `forward_price` function

import math

def forward_price(spot, interest_rate, time):
    # Compute the forward price using the formula: spot * e^(interest_rate * time)
    # math.exp(x) is a built-in function that returns e raised to the power of x
    price = spot * math.exp(interest_rate * time)
    
    # Return the result rounded to 2 decimal places as requested
    return round(price, 2)

# TODO: 2nd exercise: Define the `short_pnl` function

def short_pnl(positions, mtm):
    total_pnl = 0
    
    # We use enumerate to get both the index (i) and the strike price
    for i, strike in enumerate(positions):
        # Calculate P&L for the current contract: Strike - Market Value
        # We use the index 'i' to find the matching price in the 'mtm' list
        current_pnl = strike - mtm[i]
        
        # Add the current result to the total
        total_pnl += current_pnl
        
    return total_pnl