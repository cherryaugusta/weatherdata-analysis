# WeatherData Analysis

## Overview

The **WeatherData Analysis** project provides a simple Python class for modeling weather observations.  
Each weather observation contains:

- `city`: Name of the city
- `temperature`: Temperature in Celsius
- `humidity`: Humidity percentage
- `wind_speed`: Wind speed in km/h

This project allows users to create weather data objects and perform basic evaluations, such as checking if it is hot or windy.

---

## Disclaimer

This project is **exclusively for educational purposes and portfolio demonstration**.  
It is **not intended for production use**, meteorological forecasting, or safety-critical applications.  
All values, cities, and examples are illustrative. Use this code at your own discretion and risk.

---

## Data Definition

Each weather observation is represented by a `WeatherData` object:

| Attribute     | Type  | Description                 |
| ------------- | ----- | --------------------------- |
| `city`        | str   | Name of the city            |
| `temperature` | float | Temperature in Celsius      |
| `humidity`    | float | Humidity percentage (0–100) |
| `wind_speed`  | float | Wind speed in km/h          |

---

## Class Implementation

Located in `src/weatherdata_analysis/weather_data.py`:

```python
class WeatherData:
    """
    Represents a single weather observation.
    """

    def __init__(self, city: str, temperature: float, humidity: float, wind_speed: float):
        """
        Initialize a weather observation with city, temperature, humidity, and wind speed.
        """
        self.city = city
        self.temperature = temperature
        self.humidity = humidity
        self.wind_speed = wind_speed

    def is_hot(self) -> bool:
        """
        Returns True if temperature exceeds 30°C, else False.
        """
        return self.temperature > 30

    def is_windy(self) -> bool:
        """
        Returns True if wind speed exceeds 20 km/h, else False.
        """
        return self.wind_speed > 20
```

---

## Usage Example

```python
from weatherdata_analysis.weather_data import WeatherData

# Create a weather observation
weather = WeatherData("Delhi", 35, 60, 15)

# Check if it is hot
print(weather.is_hot())   # Output: True

# Check if it is windy
print(weather.is_windy()) # Output: False
```

---

## Project Features

- Strongly defined weather observation class
- Simple boolean methods for threshold-based checks
- Easy-to-extend structure for adding analytics

---

## Suggested Enhancements

Future improvements may include:

- Input validation (e.g., temperature ranges, humidity limits)
- Analytical functions to compute averages, extremes, or trends
- Storing multiple weather observations for batch analysis
- Integration with APIs to fetch live weather data
