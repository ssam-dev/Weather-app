#!/usr/bin/env python3
"""
Weather App - Command Line Interface (Beginner Version)

A simple command-line weather application that fetches and displays
current weather data for a user-specified location.

Features:
- Fetch current weather by city name or coordinates
- Display temperature, humidity, wind speed
- Show weather conditions with descriptions
- Convert temperature units (Celsius, Fahrenheit, Kelvin)
- Input validation and error handling
"""

import sys
import os
import io

# Configure stdout to handle Unicode on Windows
if sys.stdout.encoding not in ('utf-8', None):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.api_handler import WeatherAPIHandler, WeatherCodeInterpreter
from utils.validators import validate_location, TemperatureConverter, WindSpeedConverter


class WeatherCLI:
    """Command-line interface for weather app"""
    
    def __init__(self):
        self.api_handler = WeatherAPIHandler()
        self.temp_unit = 'C'  # Default to Celsius
        self.wind_unit = 'kmh'  # Default to km/h
    
    def display_welcome(self):
        """Display welcome message"""
        print("\n" + "="*60)
        print("WEATHER APP - Command Line Interface".center(60))
        print("="*60 + "\n")
    
    def display_menu(self):
        """Display main menu"""
        print("\nOptions:")
        print("1. Get current weather for a location")
        print("2. Set temperature unit (C/F/K)")
        print("3. Set wind speed unit (kmh/mph/ms/kn)")
        print("4. Exit")
        print("-" * 60)
    
    def display_weather(self, location: str, weather_data: dict) -> None:
        """
        Display weather information in a formatted way
        
        Args:
            location: Location name
            weather_data: Weather data dictionary
        """
        current = weather_data.get("current", {})
        
        # Get weather description
        weather_code = current.get("weather_code", 0)
        description, emoji = WeatherCodeInterpreter.get_description(weather_code)
        
        # Get temperature in selected unit
        temp_celsius = current.get("temperature_2m", 0)
        temp, temp_symbol = TemperatureConverter.convert_temperature(temp_celsius, self.temp_unit)
        
        # Get wind speed in selected unit
        wind_kmh = current.get("wind_speed_10m", 0)
        wind_speed, wind_symbol = WindSpeedConverter.convert_wind_speed(wind_kmh, self.wind_unit)
        
        # Get other data
        humidity = current.get("relative_humidity_2m", 0)
        wind_direction = current.get("wind_direction_10m", 0)
        
        # Calculate wind direction text
        directions = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
                     "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
        direction_index = int((wind_direction + 11.25) / 22.5) % 16
        direction_text = directions[direction_index]
        
        # Display formatted weather info
        print("\n" + "="*60)
        print(f"Weather for: {location}".center(60))
        print("="*60)
        print(f"\n{description}".center(60))
        print(f"\nTemperature: {temp:.1f}{temp_symbol}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed:.1f} {wind_symbol}")
        print(f"Wind Direction: {direction_text} ({wind_direction:.0f}°)")
        print(f"\nCoordinates: {weather_data['latitude']:.4f}, {weather_data['longitude']:.4f}")
        print(f"Timezone: {weather_data['timezone']}")
        print("\n" + "="*60 + "\n")
    
    def get_weather(self) -> None:
        """Get weather for user-specified location"""
        print("\n" + "-"*60)
        location_input = input("Enter location (city name or 'back' to return): ").strip()
        
        if location_input.lower() == 'back':
            return
        
        # Validate input
        is_valid, error_msg = validate_location(location_input)
        if not is_valid:
            print(f"[ERROR] {error_msg}")
            return
        
        # Get coordinates
        print("[*] Searching location...", end="", flush=True)
        coords = self.api_handler.get_coordinates(location_input)
        
        if not coords:
            print("\n[ERROR] Location not found. Please try another location.")
            return
        
        latitude, longitude, location_name = coords
        print(" ✓")
        
        # Get weather data
        print("[*] Fetching weather data...", end="", flush=True)
        weather_data = self.api_handler.get_current_weather(latitude, longitude)
        
        if not weather_data:
            print("\n[ERROR] Failed to fetch weather data. Please try again.")
            return
        
        print(" ✓")
        
        # Display weather
        self.display_weather(location_name, weather_data)
    
    def set_temperature_unit(self) -> None:
        """Set temperature unit preference"""
        print("\n" + "-"*60)
        print("Temperature units: C (Celsius), F (Fahrenheit), K (Kelvin)")
        unit_input = input("Enter unit preference: ").strip().upper()
        
        if unit_input in {'C', 'F', 'K'}:
            self.temp_unit = unit_input
            unit_names = {'C': 'Celsius', 'F': 'Fahrenheit', 'K': 'Kelvin'}
            print(f"[OK] Temperature unit set to {unit_names[unit_input]}")
        else:
            print("[ERROR] Invalid unit. Please enter C, F, or K.")
    
    def set_wind_unit(self) -> None:
        """Set wind speed unit preference"""
        print("\n" + "-"*60)
        print("Wind speed units: kmh (km/h), mph (miles/h), ms (m/s), kn (knots)")
        unit_input = input("Enter unit preference: ").strip().lower()
        
        if unit_input in {'kmh', 'mph', 'ms', 'kn'}:
            self.wind_unit = unit_input
            unit_names = {'kmh': 'km/h', 'mph': 'mph', 'ms': 'm/s', 'kn': 'knots'}
            print(f"[OK] Wind speed unit set to {unit_names[unit_input]}")
        else:
            print("[ERROR] Invalid unit. Please enter kmh, mph, ms, or kn.")
    
    def run(self) -> None:
        """Main application loop"""
        self.display_welcome()
        
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == '1':
                self.get_weather()
            elif choice == '2':
                self.set_temperature_unit()
            elif choice == '3':
                self.set_wind_unit()
            elif choice == '4':
                print("\n[*] Thank you for using Weather App!")
                break
            else:
                print("[ERROR] Invalid choice. Please enter 1-4.")


def main():
    """Entry point"""
    try:
        app = WeatherCLI()
        app.run()
    except KeyboardInterrupt:
        print("\n\n[*] Application interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
