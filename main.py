# Black-Scholes Option Pricing Engine
# Author: [Your Name]
# Description: Calculates the fair value of European Call and Put options using the Black-Scholes-Merton model.
# Includes sensitivity analysis for Volatility (Vega).

import numpy as np
from scipy.stats import norm

def black_scholes(S, K, T, r, sigma, option_type='call'):
    """
    Calculates the theoretical price of an option.
    
    Parameters:
    S (float): Current Stock Price
    K (float): Strike Price
    T (float): Time to Maturity (in years)
    r (float): Risk-Free Interest Rate (decimal, e.g., 0.05)
    sigma (float): Volatility (Standard Deviation of returns, decimal)
    option_type (str): 'call' or 'put'
    
    Returns:
    float: The fair value price of the option.
    """
    
    # Calculate d1 and d2 (Probability factors)
    # d1 measures the probability of the option ending up "in the money" vs. current price
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    
    if option_type == 'call':
        # Call Price Formula: S * N(d1) - K * e^(-rT) * N(d2)
        price = (S * norm.cdf(d1)) - (K * np.exp(-r * T) * norm.cdf(d2))
    elif option_type == 'put':
        # Put Price Formula: K * e^(-rT) * N(-d2) - S * N(-d1)
        price = (K * np.exp(-r * T) * norm.cdf(-d2)) - (S * norm.cdf(-d1))
    else:
        raise ValueError("Invalid option type. Use 'call' or 'put'.")
        
    return price

if __name__ == "__main__":
    # --- Simulation Parameters ---
    CURRENT_PRICE = 580.99
    STRIKE_PRICE = 600.00
    TIME_TO_EXPIRY = 1.0 # 1 Year
    RISK_FREE_RATE = 0.045 # 4.5%
    
    print(f"--- Black-Scholes Pricing Model ---")
    print(f"Asset Price: ${CURRENT_PRICE}")
    print(f"Strike Price: ${STRIKE_PRICE}")
    
    # Scenario 1: Low Volatility (Calm Market)
    vol_low = 0.132
    call_low = black_scholes(CURRENT_PRICE, STRIKE_PRICE, TIME_TO_EXPIRY, RISK_FREE_RATE, vol_low, 'call')
    
    # Scenario 2: High Volatility (Crisis Market)
    vol_high = 0.30
    call_high = black_scholes(CURRENT_PRICE, STRIKE_PRICE, TIME_TO_EXPIRY, RISK_FREE_RATE, vol_high, 'call')
    
    print(f"\n--- Volatility Sensitivity Analysis (Vega) ---")
    print(f"1. Low Volatility ({vol_low*100}%): Call Price = ${call_low:.2f}")
    print(f"2. High Volatility ({vol_high*100}%): Call Price = ${call_high:.2f}")
    
    vega_impact = call_high - call_low
    print(f"\nImpact of Volatility Spike: +${vega_impact:.2f}")
    print("Conclusion: Option prices increase as volatility increases (Positive Vega).")