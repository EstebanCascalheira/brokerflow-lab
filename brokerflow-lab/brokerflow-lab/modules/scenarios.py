def apply_spot_shock(S: float, shock_pct: float) -> float:
    return S * (1 + shock_pct / 100)


def apply_vol_shock(sigma: float, shock_points: float) -> float:
    return max(sigma + shock_points / 100, 0.0001)


def apply_time_decay(T: float, days_forward: int) -> float:
    return max(T - days_forward / 365, 1 / 365)


def scenario_pnl(initial_price: float, scenario_price: float, quantity: int, side: str) -> float:
    multiplier = 1 if side.lower() == "buy" else -1
    return (scenario_price - initial_price) * quantity * multiplier
