# Black-Scholes Option Pricing Engine

## 📉 Project Overview
**Objective:** To engineer a pricing engine for European Call and Put options based on the Nobel Prize-winning Black-Scholes-Merton model.

**Context:** Derivatives trading relies on finding the "Fair Value" of a contract. This model uses stochastic calculus principles to price options based on the underlying asset price, time to maturity, risk-free rates, and most importantly, volatility.

## ⚡ Key Features
* **Pricing Algorithm:** Implements the closed-form analytic solution for option valuation.
* **Vega Sensitivity Analysis:** Demonstrates the non-linear relationship between Volatility ($\sigma$) and Option Price.
* **Risk-Neutral Valuation:** Incorporates risk-free rate assumptions ($r$) for discounting future payoffs.

## 🧠 Quantitative Insight (The "Greeks")
The model demonstrates **Positive Vega**.
* **Scenario A (13% Volatility):** Option Price = **$34.22**
* **Scenario B (30% Volatility):** Option Price = **$72.59**

**Model Output Verification:**

![Black Scholes Vega Analysis](black_scholes_output.png)

**Conclusion:** Uncertainty adds value to an option contract. A higher volatility increases the probability of the asset price swinging deep "in-the-money," exponentially increasing the contract's potential payout while the downside risk remains fixed (limited to the premium paid).

## 💻 Tech Stack
* **Python:** Core logic.
* **NumPy:** Vectorized mathematical operations.
* **SciPy:** Cumulative Normal Distribution function (`norm.cdf`).

## 🚀 How to Run
1.  Clone the repo:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/options-pricing-engine.git](https://github.com/YOUR_USERNAME/options-pricing-engine.git)
    ```
2.  Run the pricer:
    ```bash
    python main.py
    ```