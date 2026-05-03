import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from modules.pricing import black_scholes_price
from modules.greeks import all_greeks
from modules.quote_engine import calculate_spread, build_quote, moneyness
from modules.market_data import DEFAULT_UNDERLYINGS, simple_skew
from modules.scenarios import apply_spot_shock, apply_vol_shock, apply_time_decay, scenario_pnl
from modules.strategies import strategy_payoff
from utils.formatting import money, pct

st.set_page_config(page_title="BrokerFlow Lab", page_icon="📈", layout="wide")

st.title("BrokerFlow Lab")
st.subheader("Interactive Options Brokerage Simulator")
st.write(
    "This app simulates a simplified options brokerage workflow: client request, "
    "Black-Scholes pricing, bid/ask quote construction, Greeks analysis, volatility skew, "
    "strategy payoff and market scenario analysis."
)

with st.sidebar:
    st.header("Client Request")
    underlying = st.selectbox("Underlying", list(DEFAULT_UNDERLYINGS.keys()))
    defaults = DEFAULT_UNDERLYINGS[underlying]

    side = st.radio("Client side", ["Buy", "Sell"], horizontal=True)
    option_type = st.radio("Option type", ["Call", "Put"], horizontal=True)
    quantity = st.number_input("Quantity", min_value=1, value=100, step=10)
    S = st.number_input("Spot price", min_value=1.0, value=float(defaults["spot"]), step=1.0)
    K = st.number_input("Strike", min_value=1.0, value=float(round(defaults["spot"] * 1.02, 2)), step=1.0)
    maturity_months = st.slider("Maturity in months", min_value=1, max_value=24, value=3)
    T = maturity_months / 12
    sigma = st.slider("Implied volatility", min_value=5, max_value=100, value=int(defaults["iv"] * 100)) / 100
    r = st.slider("Risk-free rate", min_value=0.0, max_value=8.0, value=3.0, step=0.25) / 100

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
mid = black_scholes_price(S, K, T, r, sigma, option_type.lower())
money_ratio = moneyness(S, K)
spread = calculate_spread(mid, sigma, T, int(quantity), money_ratio)
quote = build_quote(mid, spread)

greeks = all_greeks(S, K, T, r, sigma, option_type.lower())

with col1:
    st.metric("Theoretical Mid", money(quote["Mid"]))
with col2:
    st.metric("Bid", money(quote["Bid"]))
with col3:
    st.metric("Ask", money(quote["Ask"]))
with col4:
    st.metric("Spread", money(quote["Spread"]))

st.markdown("### Client Request Summary")
st.info(
    f"Client wants to **{side.lower()} {quantity} {underlying} {option_type}s**, "
    f"strike **{K:.2f}**, maturity **{maturity_months}M**, spot **{S:.2f}**, IV **{pct(sigma)}**."
)

left, right = st.columns([1, 1])

with left:
    st.markdown("### Greeks")
    greeks_df = pd.DataFrame(
        {"Greek": list(greeks.keys()), "Value": [round(v, 6) for v in greeks.values()]}
    )
    st.dataframe(greeks_df, hide_index=True, use_container_width=True)

    if abs(greeks["Delta"]) > 0.5:
        st.write("The option has a high directional exposure to the underlying price.")
    if abs(greeks["Vega"]) > 0.10:
        st.write("Vega is significant: implied volatility changes have a strong impact on the option value.")

with right:
    st.markdown("### Volatility Skew")
    strikes = np.linspace(S * 0.75, S * 1.25, 11)
    vols = simple_skew(strikes, S, sigma)

    fig, ax = plt.subplots()
    ax.plot(strikes, [v * 100 for v in vols], marker="o")
    ax.set_xlabel("Strike")
    ax.set_ylabel("Implied Volatility (%)")
    ax.set_title("Toy Equity Volatility Skew")
    st.pyplot(fig)

st.markdown("### Market Scenario Analysis")
sc1, sc2, sc3 = st.columns(3)
with sc1:
    spot_shock = st.slider("Spot shock (%)", -30, 30, 5)
with sc2:
    vol_shock = st.slider("Vol shock (vol points)", -30, 30, 5)
with sc3:
    days_forward = st.slider("Time decay (days)", 0, 90, 7)

scenario_S = apply_spot_shock(S, spot_shock)
scenario_sigma = apply_vol_shock(sigma, vol_shock)
scenario_T = apply_time_decay(T, days_forward)
scenario_price = black_scholes_price(scenario_S, K, scenario_T, r, scenario_sigma, option_type.lower())
pnl = scenario_pnl(mid, scenario_price, int(quantity), side)

sc_col1, sc_col2, sc_col3 = st.columns(3)
with sc_col1:
    st.metric("Scenario Price", money(scenario_price), delta=money(scenario_price - mid))
with sc_col2:
    st.metric("Scenario Spot", money(scenario_S))
with sc_col3:
    st.metric("Total P&L Impact", money(pnl))

st.markdown("### Strategy Payoff")
strategy = st.selectbox("Strategy", ["Long Call", "Long Put", "Bull Call Spread", "Straddle"])
spot_range = np.linspace(S * 0.5, S * 1.5, 200)
payoff = strategy_payoff(strategy, spot_range, K, mid)

fig2, ax2 = plt.subplots()
ax2.plot(spot_range, payoff)
ax2.axhline(0, linestyle="--", linewidth=1)
ax2.axvline(S, linestyle="--", linewidth=1)
ax2.set_xlabel("Underlying Price at Maturity")
ax2.set_ylabel("P&L per option")
ax2.set_title(f"{strategy} Payoff")
st.pyplot(fig2)

st.markdown("---")
st.caption(
    "Educational project only. Prices and spreads are simplified and should not be used for trading decisions."
)
