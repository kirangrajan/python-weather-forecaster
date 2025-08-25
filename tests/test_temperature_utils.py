from backend.utils import temperature_utils
import pytest

def test_celsius_to_fahrenheit():
    assert temperature_utils.celsius_to_fahrenheit(0) == 32.0
    assert temperature_utils.celsius_to_fahrenheit(100) == 212.0
    assert temperature_utils.celsius_to_fahrenheit(-40) == -40.0

def test_fahrenheit_to_celsius():
    assert temperature_utils.fahrenheit_to_celsius(32) == 0.0
    assert temperature_utils.fahrenheit_to_celsius(212) == 100.0
    assert temperature_utils.fahrenheit_to_celsius(-40) == -40.0

def test_get_summary_for_temperature():
    assert temperature_utils.get_summary_for_temperature(-15) == "Freezing"
    assert temperature_utils.get_summary_for_temperature(-5) == "Bracing"
    assert temperature_utils.get_summary_for_temperature(3) == "Chilly"
    assert temperature_utils.get_summary_for_temperature(10) == "Cool"
    assert temperature_utils.get_summary_for_temperature(18) == "Mild"
    assert temperature_utils.get_summary_for_temperature(23) == "Balmy"
    assert temperature_utils.get_summary_for_temperature(28) == "Warm"
    assert temperature_utils.get_summary_for_temperature(33) == "Sweltering"
    assert temperature_utils.get_summary_for_temperature(40) == "Scorching"
