import pytest
from weatherdata_analysis.weather_data import WeatherData

def test_weatherdata_attributes():
    weather = WeatherData("Delhi", 35, 60, 15)
    assert weather.city == "Delhi"
    assert weather.temperature == 35
    assert weather.humidity == 60
    assert weather.wind_speed == 15

def test_is_hot_true():
    weather = WeatherData("Mumbai", 40, 70, 10)
    assert weather.is_hot() is True

def test_is_hot_false():
    weather = WeatherData("London", 25, 80, 5)
    assert weather.is_hot() is False

def test_is_windy_true():
    weather = WeatherData("Chicago", 22, 50, 25)
    assert weather.is_windy() is True

def test_is_windy_false():
    weather = WeatherData("Tokyo", 28, 65, 10)
    assert weather.is_windy() is False
