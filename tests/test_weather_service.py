from backend.services.weather_service import get_weather_forecast, get_weather_forecasts
from backend.models.weather_forecast import WeatherForecast
import pytest


def test_get_weather_forecast():
    """Test single weather forecast generation"""
    forecast = get_weather_forecast("London")
    
    assert isinstance(forecast, WeatherForecast)
    assert forecast.city == "London"
    assert isinstance(forecast.temperature_c, int)
    assert isinstance(forecast.temperature_f, int)
    assert forecast.summary in [
        "Freezing", "Bracing", "Chilly", "Cool", 
        "Mild", "Balmy", "Warm", "Sweltering", "Scorching"
    ]

@pytest.mark.asyncio
async def test_get_weather_forecasts():
    """Test multi-day weather forecasts generation"""
    forecasts = await get_weather_forecasts()
    
    assert isinstance(forecasts, list)
    assert len(forecasts) == 5
    
    for forecast in forecasts:
        assert isinstance(forecast, WeatherForecast)
        assert isinstance(forecast.temperature_c, int)
        assert isinstance(forecast.temperature_f, int)