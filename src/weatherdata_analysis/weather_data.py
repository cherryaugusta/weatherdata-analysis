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
        Determines if the temperature exceeds 30°C.
        Returns True if hot, otherwise False.
        """
        return self.temperature > 30

    def is_windy(self) -> bool:
        """
        Determines if the wind speed exceeds 20 km/h.
        Returns True if windy, otherwise False.
        """
        return self.wind_speed > 20
