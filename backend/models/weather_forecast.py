from typing import Optional
from pydantic import BaseModel

class WeatherForecast(BaseModel):
    date: str
    city: Optional[str] = None
    temperature_c: float
    temperature_f: float
    summary: str
