from fastapi import FastAPI
from backend.models.weather_forecast import WeatherForecast

from fastapi.middleware.cors import CORSMiddleware

from backend.services.weather_service import get_weather_forecast
from backend.services.weather_service import get_weather_forecasts

from typing import List

app = FastAPI(title="Weather API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/getforecastByCity", response_model=WeatherForecast)
def forecast(city: str):
    return get_weather_forecast(city)

@app.get("/getWeatherForecast", response_model=List[WeatherForecast])
async def get_all() -> List[WeatherForecast]:
    return await get_weather_forecasts()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)