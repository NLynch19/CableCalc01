def calculate_apparent_power(power_kw: float, pf: float, efficiency_percent: float) -> float:
    """
    Calculate apparent power in kVA.
    """
    if pf <= 0 or efficiency_percent <= 0:
        return 0.0
    return round(power_kw / (pf * efficiency_percent / 100), 2)


def calculate_full_load_current(apparent_power_kVA: float, voltage: float, phase: str) -> float:
    """
    Calculate full load current in Amps.
    """
    if voltage <= 0 or apparent_power_kVA <= 0:
        return 0.0
    multiplier = 1.732 if phase == "3ph" else 1.0
    return round((apparent_power_kVA * 1000) / (voltage * multiplier), 2)


def calculate_starting_current(full_load_current: float, start_factor: float) -> float:
    """
    Calculate starting current in Amps.
    """
    if full_load_current <= 0 or start_factor <= 0:
        return 0.0
    return round(full_load_current * start_factor, 2)
