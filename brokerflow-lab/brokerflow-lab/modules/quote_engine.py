def moneyness(S: float, K: float) -> float:
    return S / K


def calculate_spread(mid_price: float, sigma: float, T: float, quantity: int, money: float) -> float:
    """
    Simple educational spread model.
    Spread widens when volatility, maturity, size or distance from ATM increases.
    """
    base = max(0.02 * mid_price, 0.02)
    vol_component = mid_price * 0.08 * sigma
    maturity_component = mid_price * 0.015 * T
    size_component = mid_price * min(quantity / 10000, 0.04)
    moneyness_component = mid_price * min(abs(money - 1) * 0.12, 0.04)
    spread = base + vol_component + maturity_component + size_component + moneyness_component
    return round(max(spread, 0.01), 4)


def build_quote(mid_price: float, spread: float) -> dict:
    bid = max(mid_price - spread / 2, 0)
    ask = mid_price + spread / 2
    return {"Mid": mid_price, "Bid": bid, "Ask": ask, "Spread": spread}
