DEFAULT_UNDERLYINGS = {
    "Tesla": {"ticker": "TSLA", "spot": 250.0, "iv": 0.45},
    "Apple": {"ticker": "AAPL", "spot": 190.0, "iv": 0.28},
    "S&P 500 ETF": {"ticker": "SPY", "spot": 520.0, "iv": 0.18},
    "Nasdaq ETF": {"ticker": "QQQ", "spot": 450.0, "iv": 0.22},
}


def simple_skew(strikes, atm_strike: float, base_vol: float):
    """Toy equity skew: lower strikes have higher IV, higher strikes lower IV."""
    vols = []
    for k in strikes:
        distance = (k / atm_strike) - 1
        skew_adjustment = -0.30 * distance
        vols.append(max(base_vol + skew_adjustment, 0.05))
    return vols
