import math
from scipy.stats import norm


def _validate_inputs(S: float, K: float, T: float, sigma: float) -> None:
    if S <= 0:
        raise ValueError("Spot price must be positive.")
    if K <= 0:
        raise ValueError("Strike must be positive.")
    if T <= 0:
        raise ValueError("Maturity must be positive.")
    if sigma <= 0:
        raise ValueError("Volatility must be positive.")


def d1(S: float, K: float, T: float, r: float, sigma: float) -> float:
    _validate_inputs(S, K, T, sigma)
    return (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))


def d2(S: float, K: float, T: float, r: float, sigma: float) -> float:
    return d1(S, K, T, r, sigma) - sigma * math.sqrt(T)


def black_scholes_price(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
) -> float:
    """Return Black-Scholes price for a European call or put."""
    _validate_inputs(S, K, T, sigma)
    opt = option_type.lower()
    d_1 = d1(S, K, T, r, sigma)
    d_2 = d2(S, K, T, r, sigma)

    if opt == "call":
        return S * norm.cdf(d_1) - K * math.exp(-r * T) * norm.cdf(d_2)
    if opt == "put":
        return K * math.exp(-r * T) * norm.cdf(-d_2) - S * norm.cdf(-d_1)
    raise ValueError("option_type must be 'call' or 'put'.")
