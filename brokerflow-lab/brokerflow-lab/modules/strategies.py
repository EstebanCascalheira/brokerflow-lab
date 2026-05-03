import numpy as np


def long_call_payoff(spot_range, strike: float, premium: float):
    return np.maximum(spot_range - strike, 0) - premium


def long_put_payoff(spot_range, strike: float, premium: float):
    return np.maximum(strike - spot_range, 0) - premium


def bull_call_spread_payoff(spot_range, lower_strike: float, upper_strike: float, net_premium: float):
    return np.maximum(spot_range - lower_strike, 0) - np.maximum(spot_range - upper_strike, 0) - net_premium


def straddle_payoff(spot_range, strike: float, call_premium: float, put_premium: float):
    return np.maximum(spot_range - strike, 0) + np.maximum(strike - spot_range, 0) - call_premium - put_premium


def strategy_payoff(strategy: str, spot_range, strike: float, premium: float):
    strategy = strategy.lower()
    if strategy == "long call":
        return long_call_payoff(spot_range, strike, premium)
    if strategy == "long put":
        return long_put_payoff(spot_range, strike, premium)
    if strategy == "bull call spread":
        return bull_call_spread_payoff(spot_range, strike, strike * 1.10, premium * 0.65)
    if strategy == "straddle":
        return straddle_payoff(spot_range, strike, premium, premium * 0.85)
    raise ValueError("Unknown strategy.")
