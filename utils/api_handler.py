"""
API Handler Module
Handles all API calls to OpenWeatherMap API
"""

import requests
from typing import Dict, Optional, Tuple


class WeatherAPIHandler:
    """
    Handles weather API requests using OpenWeatherMap API
    Uses the free tier which doesn't require authentication for basic queries
    """
    
    BASE_URL = "https://api.open-meteo.com/v1/forecast"
    GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
    
    @staticmethod
    def get_coordinates(location: str) -> Optional[Tuple[float, float, str]]:
        """
        Get latitude and longitude for a given location
        
        Args:
            location: City name or location string
            
        Returns:
            Tuple of (latitude, longitude, full_location_name) or None if not found
        """
        try:
            params = {
                "name": location,
                "count": 1,
                "language": "en",
                "format": "json"
            }
            
            response = requests.get(WeatherAPIHandler.GEO_URL, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            if data.get("results") and len(data["results"]) > 0:
                result = data["results"][0]
                lat = result.get("latitude")
                lon = result.get("longitude")
                name = result.get("name")
                country = result.get("country", "")
                admin = result.get("admin1", "")
                
                full_name = f"{name}"
                if admin:
                    full_name += f", {admin}"
                if country:
                    full_name += f", {country}"
                
                return lat, lon, full_name
            
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching coordinates: {e}")
            return None
    
    @staticmethod
    def get_current_weather(latitude: float, longitude: float) -> Optional[Dict]:
        """
        Fetch current weather data for given coordinates
        
        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            
        Returns:
            Dictionary with weather data or None if request fails
        """
        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,wind_direction_10m",
                "timezone": "auto"
            }
            
            response = requests.get(WeatherAPIHandler.BASE_URL, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            if "current" in data:
                return {
                    "current": data["current"],
                    "timezone": data.get("timezone", "UTC"),
                    "latitude": latitude,
                    "longitude": longitude
                }
            
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data: {e}")
            return None
    
    @staticmethod
    def get_forecast(latitude: float, longitude: float, days: int = 7) -> Optional[Dict]:
        """
        Fetch forecast data for given coordinates
        
        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            days: Number of days to forecast (1-16)
            
        Returns:
            Dictionary with forecast data or None if request fails
        """
        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max",
                "timezone": "auto",
                "forecast_days": min(days, 16)
            }
            
            response = requests.get(WeatherAPIHandler.BASE_URL, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            if "daily" in data:
                return {
                    "daily": data["daily"],
                    "timezone": data.get("timezone", "UTC")
                }
            
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching forecast data: {e}")
            return None


class WeatherCodeInterpreter:
    """
    Interprets WMO weather codes to human-readable descriptions
    """
    
    WMO_CODES = {
        0: ("Clear sky", "SUN"),
        1: ("Mainly clear", "SUN"),
        2: ("Partly cloudy", "CLOUDS"),
        3: ("Overcast", "CLOUDS"),
        45: ("Foggy", "FOG"),
        48: ("Depositing rime fog", "FOG"),
        51: ("Light drizzle", "DRIZZLE"),
        53: ("Moderate drizzle", "DRIZZLE"),
        55: ("Dense drizzle", "DRIZZLE"),
        61: ("Slight rain", "RAIN"),
        63: ("Moderate rain", "RAIN"),
        65: ("Heavy rain", "RAIN"),
        71: ("Slight snow", "SNOW"),
        73: ("Moderate snow", "SNOW"),
        75: ("Heavy snow", "SNOW"),
        77: ("Snow grains", "SNOW"),
        80: ("Slight rain showers", "RAIN"),
        81: ("Moderate rain showers", "RAIN"),
        82: ("Violent rain showers", "RAIN"),
        85: ("Slight snow showers", "SNOW"),
        86: ("Heavy snow showers", "SNOW"),
        95: ("Thunderstorm", "STORM"),
        96: ("Thunderstorm with slight hail", "STORM"),
        99: ("Thunderstorm with heavy hail", "STORM"),
    }
    
    @staticmethod
    def get_description(code: int) -> Tuple[str, str]:
        """
        Get human-readable description and type for a weather code
        
        Args:
            code: WMO weather code
            
        Returns:
            Tuple of (description, type)
        """
        return WeatherCodeInterpreter.WMO_CODES.get(code, ("Unknown", "?"))
