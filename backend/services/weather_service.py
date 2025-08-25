from backend.models.weather_forecast import WeatherForecast
from backend.utils.temperature_utils import celsius_to_fahrenheit
from backend.utils.temperature_utils import get_summary_for_temperature

from datetime import datetime, timedelta
import random
from typing import List


def get_weather_forecast(city: str) -> WeatherForecast:
    temp_c = 20.0
    return WeatherForecast(
        date=datetime.now().strftime("%Y-%m-%d"),
        city=city,
        temperature_c=temp_c,
        temperature_f=celsius_to_fahrenheit(temp_c),
        summary="Sunny"
    )

    
async def get_weather_forecasts() -> List[WeatherForecast]:
    """Get 5-day weather forecast with dynamic temperatures"""
    forecasts = []
    
    for i in range(5):
        temp_c = random.randint(-15, 40)
        temp_f = celsius_to_fahrenheit(temp_c)
        summary = get_summary_for_temperature(temp_c)
        
        forecast_date = datetime.now() + timedelta(days=i)
        
        forecast = WeatherForecast(
            date=forecast_date.strftime("%Y-%m-%d"),
            temperature_c=temp_c,
            temperature_f=temp_f,
            summary=summary,
            city=None
        )
        forecasts.append(forecast)
    
    return forecasts