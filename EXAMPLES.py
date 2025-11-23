#!/usr/bin/env python3
"""
Weather App - Examples and Usage Guide
"""

# ============================================================================
# EXAMPLE 1: Using the API Handler Directly
# ============================================================================

from utils.api_handler import WeatherAPIHandler, WeatherCodeInterpreter

# Get weather for a location
coordinates = WeatherAPIHandler.get_coordinates("Paris")
if coordinates:
    lat, lon, location_name = coordinates
    print(f"Location: {location_name}")
    
    # Get current weather
    weather_data = WeatherAPIHandler.get_current_weather(lat, lon)
    if weather_data:
        current = weather_data["current"]
        code = current["weather_code"]
        desc, weather_type = WeatherCodeInterpreter.get_description(code)
        print(f"Current: {weather_type} - {desc}")
        print(f"Temperature: {current['temperature_2m']}C")
    
    # Get forecast
    forecast_data = WeatherAPIHandler.get_forecast(lat, lon, 7)
    if forecast_data:
        daily = forecast_data["daily"]
        print(f"7-day forecast available")


# ============================================================================
# EXAMPLE 2: Using Input Validation
# ============================================================================

from utils.validators import validate_location, TemperatureConverter, WindSpeedConverter

# Validate user input
location = "New York, USA"
is_valid, error_msg = validate_location(location)
print(f"Location valid: {is_valid}")

# Invalid inputs
invalid_locations = ["", "x", "123!@#"]
for loc in invalid_locations:
    is_valid, msg = validate_location(loc)
    if not is_valid:
        print(f"'{loc}': {msg}")


# ============================================================================
# EXAMPLE 3: Temperature and Wind Conversion
# ============================================================================

# Convert temperature
temps_c = [0, 10, 20, 30]
for temp_c in temps_c:
    temp_f, _ = TemperatureConverter.convert_temperature(temp_c, 'F')
    temp_k, _ = TemperatureConverter.convert_temperature(temp_c, 'K')
    print(f"{temp_c}C = {temp_f}F = {temp_k}K")

# Convert wind speeds
speeds_kmh = [5, 10, 20, 50]
for speed in speeds_kmh:
    mph, _ = WindSpeedConverter.convert_wind_speed(speed, 'mph')
    ms, _ = WindSpeedConverter.convert_wind_speed(speed, 'ms')
    print(f"{speed} km/h = {mph:.2f} mph = {ms:.2f} m/s")


# ============================================================================
# EXAMPLE 4: Weather Code Lookup
# ============================================================================

# All available weather codes
codes_to_check = {
    0: "Clear sky",
    3: "Overcast", 
    61: "Slight rain",
    65: "Heavy rain",
    71: "Slight snow",
    80: "Rain showers",
    95: "Thunderstorm"
}

print("\nWeather Code Reference:")
for code, expected in codes_to_check.items():
    desc, weather_type = WeatherCodeInterpreter.get_description(code)
    print(f"Code {code}: {weather_type} - {desc}")


# ============================================================================
# EXAMPLE 5: Complete Weather Workflow
# ============================================================================

def get_weather_summary(city_name):
    """Get a complete weather summary for a city"""
    
    # Step 1: Get coordinates
    coords = WeatherAPIHandler.get_coordinates(city_name)
    if not coords:
        return f"City '{city_name}' not found"
    
    lat, lon, full_name = coords
    
    # Step 2: Get current weather
    weather = WeatherAPIHandler.get_current_weather(lat, lon)
    if not weather:
        return "Could not fetch weather data"
    
    current = weather["current"]
    
    # Step 3: Format output
    temp_c = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    wind_kmh = current["wind_speed_10m"]
    code = current["weather_code"]
    
    # Convert to preferred units
    temp_f, temp_symbol = TemperatureConverter.convert_temperature(temp_c, 'F')
    wind_mph, wind_symbol = WindSpeedConverter.convert_wind_speed(wind_kmh, 'mph')
    desc, weather_type = WeatherCodeInterpreter.get_description(code)
    
    # Build summary
    summary = f"""
    Weather Summary for {full_name}
    {"-" * 40}
    Condition: {weather_type} - {desc}
    Temperature: {temp_c}C / {temp_f:.1f}F
    Humidity: {humidity}%
    Wind: {wind_kmh} km/h / {wind_mph:.1f} mph
    """
    
    return summary

# Usage
print(get_weather_summary("Sydney"))


# ============================================================================
# TIPS AND TRICKS
# ============================================================================

"""
TIPS FOR USING THE WEATHER APP:

1. API RATE LIMITS
   - Open-Meteo has generous free tier limits
   - No API key required
   - Caching is handled by the API

2. LOCATION NAMES
   - Works best with city names: "London", "Tokyo", "New York"
   - Also works with: "London, UK", "Paris, France"
   - Try more specific names if not found

3. WEATHER CODES
   Reference: WMO (World Meteorological Organization) codes
   - 0-3: Clear to overcast
   - 45-48: Fog
   - 51-67: Precipitation (rain/drizzle)
   - 71-77: Snow
   - 80-82: Rain showers
   - 85-86: Snow showers
   - 95-99: Thunderstorms

4. UNIT CONVERSIONS
   Temperature:
   - Celsius (C): Used in most countries
   - Fahrenheit (F): Used in USA
   - Kelvin (K): Used in science
   
   Wind Speed:
   - km/h: Kilometers per hour
   - mph: Miles per hour
   - m/s: Meters per second
   - kn: Knots (nautical)

5. ERROR HANDLING
   Always check return values:
   - get_coordinates() returns None if location not found
   - get_current_weather() returns None if API fails
   - validate_location() returns (False, error_msg) for invalid input

6. PERFORMANCE
   - First call may be slower
   - Subsequent calls are faster (API caching)
   - Geocoding lookup is cached

7. OFFLINE FUNCTIONALITY
   - App requires internet connection
   - No offline mode available
   - Check internet connection if API fails

8. EXTENDING THE APP
   - Add more weather data fields
   - Integrate with mobile devices
   - Add alerts and notifications
   - Store historical data
   - Create weather comparison tools
"""


# ============================================================================
# TROUBLESHOOTING
# ============================================================================

"""
COMMON ISSUES AND SOLUTIONS:

Issue: "ModuleNotFoundError: No module named 'requests'"
Solution: pip install requests

Issue: "Location not found"
Solutions:
  - Try a more specific location name
  - Check spelling
  - Try: "City, Country" format
  - Use major cities (they're always found)

Issue: "Connection error" or "Timeout"
Solutions:
  - Check internet connection
  - Try again in a few seconds
  - API may be temporarily unavailable

Issue: "Invalid temperature/wind unit"
Solutions:
  - Temperature: Use only C, F, or K
  - Wind: Use only kmh, mph, ms, or kn
  - Case-insensitive for most inputs

Issue: "GUI window doesn't appear"
Solutions:
  - Tkinter should be installed by default on Windows
  - On Linux: sudo apt-get install python3-tk
  - On macOS: Usually pre-installed

Issue: "Unicode encoding error"
Solutions:
  - Already fixed in v2.0
  - Use Python 3.6+
  - Windows should work fine with provided code

Issue: Slow response times
Solutions:
  - First call is normal (API response time)
  - Second+ calls are faster
  - Check your internet speed
  - Try different location or wait a moment
"""
