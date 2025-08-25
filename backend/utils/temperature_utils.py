def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9.0 / 5.0 + 32.0

def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32.0) * 5.0 / 9.0


def get_summary_for_temperature(temp_c: int) -> str:
    """Return weather summary based on Celsius temperature"""
    if temp_c <= -10:
        return "Freezing"
    elif temp_c <= 0:
        return "Bracing"
    elif temp_c <= 5:
        return "Chilly"
    elif temp_c <= 15:
        return "Cool"
    elif temp_c <= 20:
        return "Mild"
    elif temp_c <= 25:
        return "Balmy"
    elif temp_c <= 30:
        return "Warm"
    elif temp_c <= 35:
        return "Sweltering"
    else:
        return "Scorching"