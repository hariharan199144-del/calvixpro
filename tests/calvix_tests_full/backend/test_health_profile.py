"""Health profile logic tests."""


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    height_m = height_cm / 100
    return round(weight_kg / (height_m * height_m), 2)


def test_bmi_calculation():
    assert calculate_bmi(172, 70) == 23.66
