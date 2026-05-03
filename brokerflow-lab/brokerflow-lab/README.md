# BrokerFlow Lab

BrokerFlow Lab is an interactive options brokerage simulator built with Python and Streamlit.

## Features

- Client request simulation
- Black-Scholes option pricing
- Bid/ask quote construction
- Greeks calculation: Delta, Gamma, Vega, Theta, Rho
- Implied volatility skew visualization
- Market scenario analysis
- Option strategy payoff visualization

## Motivation

This project was inspired by financial markets and brokerage training at Market Securities in London. It connects brokerage concepts such as client flow, pricing, market-making and order execution with derivatives pricing and market risk analysis.

## Technologies

Python, Streamlit, NumPy, Pandas, SciPy, Matplotlib

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Live demo

Deploy with Streamlit Community Cloud to obtain a public URL such as:

```text
https://brokerflow-lab.streamlit.app
```

## Disclaimer

Educational project only. Prices, spreads and scenarios are simplified and should not be used for trading decisions.
