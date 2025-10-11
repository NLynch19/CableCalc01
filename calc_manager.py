def calculate_full_load_current(power_kw, pf, efficiency, voltage):
    apparent_power_kVA = power_kw / (pf * efficiency / 100)
    current = (apparent_power_kVA * 1000) / voltage
    return round(current, 2)
