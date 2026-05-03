import math
from scipy.stats import norm
from modules.pricing import d1, d2


def delta(S: float, K: float, T: float, r: float, sigma: float, option_type: str) -> float:
    d_1 = d1(S, K, T, r, sigma)
    if option_type.lower() == "call":
        return norm.cdf(d_1)
    return norm.cdf(d_1) - 1


def gamma(S: float, K: float, T: float, r: float, sigma: float) -> float:
    d_1 = d1(S, K, T, r, sigma)
    return norm.pdf(d_1) / (S * sigma * math.sqrt(T))


def vega(S: float, K: float, T: float, r: float, sigma: float) -> float:
    """Vega for a 1 volatility point move."""
    d_1 = d1(S, K, T, r, sigma)
    return S * norm.pdf(d_1) * math.sqrt(T) / 100


def theta(S: float, K: float, T: float, r: float, sigma: float, option_type: str) -> float:
    """Theta per calendar day."""
    d_1 = d1(S, K, T, r, sigma)
    d_2 = d2(S, K, T, r, sigma)
    first = -(S * norm.pdf(d_1) * sigma) / (2 * math.sqrt(T))

    if option_type.lower() == "call":
        annual_theta = first - r * K * math.exp(-r * T) * norm.cdf(d_2)
    else:
        annual_theta = first + r * K * math.exp(-r * T) * norm.cdf(-d_2)
    return annual_theta / 365


def rho(S: float, K: float, T: float, r: float, sigma: float, option_type: str) -> float:
    """Rho for a 1 rate point move."""
    d_2 = d2(S, K, T, r, sigma)
    if option_type.lower() == "call":
        return K * T * math.exp(-r * T) * norm.cdf(d_2) / 100
    return -K * T * math.exp(-r * T) * norm.cdf(-d_2) / 100


def all_greeks(S: float, K: float, T: float, r: float, sigma: float, option_type: str) -> dict:
    return {
        "Delta": delta(S, K, T, r, sigma, option_type),
        "Gamma": gamma(S, K, T, r, sigma),
        "Vega": vega(S, K, T, r, sigma),
        "Theta/day": theta(S, K, T, r, sigma, option_type),
        "Rho": rho(S, K, T, r, sigma, option_type),
    }
