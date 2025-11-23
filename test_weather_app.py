#!/usr/bin/env python3
"""
Test script to verify the weather app components
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.api_handler import WeatherAPIHandler, WeatherCodeInterpreter
from utils.validators import validate_location, TemperatureConverter, WindSpeedConverter


def test_api_handler():
    """Test API handler functionality"""
    print("\n" + "="*60)
    print("TEST 1: API Handler")
    print("="*60)
    
    # Test coordinates
    print("\n[1a] Testing coordinates lookup for 'Tokyo'...")
    coords = WeatherAPIHandler.get_coordinates("Tokyo")
    if coords:
        lat, lon, name = coords
        print(f"[PASS] Found: {name} ({lat}, {lon})")
    else:
        print("[FAIL] Could not find coordinates")
        return False
    
    # Test weather data
    print("\n[1b] Testing weather data fetch...")
    weather = WeatherAPIHandler.get_current_weather(lat, lon)
    if weather and "current" in weather:
        current = weather["current"]
        print(f"[PASS] Weather data retrieved")
        print(f"       Temperature: {current.get('temperature_2m')}C")
        print(f"       Humidity: {current.get('relative_humidity_2m')}%")
    else:
        print("[FAIL] Could not fetch weather data")
        return False
    
    # Test forecast
    print("\n[1c] Testing 7-day forecast...")
    forecast = WeatherAPIHandler.get_forecast(lat, lon, 7)
    if forecast and "daily" in forecast:
        daily = forecast["daily"]
        print(f"[PASS] Forecast data retrieved")
        print(f"       Days available: {len(daily.get('time', []))}")
    else:
        print("[FAIL] Could not fetch forecast data")
        return False
    
    return True


def test_weather_codes():
    """Test weather code interpretation"""
    print("\n" + "="*60)
    print("TEST 2: Weather Code Interpretation")
    print("="*60 + "\n")
    
    test_cases = [
        (0, "SUN", "Clear sky"),
        (2, "CLOUDS", "Partly cloudy"),
        (61, "RAIN", "Slight rain"),
        (95, "STORM", "Thunderstorm"),
    ]
    
    all_pass = True
    for code, expected_type, expected_desc in test_cases:
        desc, weather_type = WeatherCodeInterpreter.get_description(code)
        if desc == expected_desc and weather_type == expected_type:
            print(f"[PASS] Code {code}: {weather_type} - {desc}")
        else:
            print(f"[FAIL] Code {code}: Expected '{expected_type} - {expected_desc}', got '{weather_type} - {desc}'")
            all_pass = False
    
    return all_pass


def test_validators():
    """Test input validation"""
    print("\n" + "="*60)
    print("TEST 3: Input Validation")
    print("="*60 + "\n")
    
    test_cases = [
        ("London", True),
        ("New York", True),
        ("", False),
        ("a", False),
        ("This is a very long location name that exceeds one hundred characters and should therefore fail validation", False),
        ("London@#$", False),
    ]
    
    all_pass = True
    for location, should_pass in test_cases:
        is_valid, msg = validate_location(location)
        status = "[PASS]" if is_valid == should_pass else "[FAIL]"
        print(f"{status} '{location}': Valid={is_valid}")
        if is_valid != should_pass:
            all_pass = False
    
    return all_pass


def test_temperature_conversion():
    """Test temperature unit conversion"""
    print("\n" + "="*60)
    print("TEST 4: Temperature Conversion")
    print("="*60 + "\n")
    
    test_temp_c = 20.0
    
    # Test Celsius
    temp, unit = TemperatureConverter.convert_temperature(test_temp_c, 'C')
    print(f"[TEST] {test_temp_c}C -> Celsius: {temp}{unit}")
    
    # Test Fahrenheit
    temp_f, unit_f = TemperatureConverter.convert_temperature(test_temp_c, 'F')
    expected_f = (test_temp_c * 9/5) + 32
    if abs(temp_f - expected_f) < 0.01:
        print(f"[PASS] {test_temp_c}C -> Fahrenheit: {temp_f}{unit_f} (Expected: {expected_f})")
    else:
        print(f"[FAIL] {test_temp_c}C -> Fahrenheit: {temp_f}{unit_f} (Expected: {expected_f})")
        return False
    
    # Test Kelvin
    temp_k, unit_k = TemperatureConverter.convert_temperature(test_temp_c, 'K')
    expected_k = test_temp_c + 273.15
    if abs(temp_k - expected_k) < 0.01:
        print(f"[PASS] {test_temp_c}C -> Kelvin: {temp_k}{unit_k} (Expected: {expected_k})")
    else:
        print(f"[FAIL] {test_temp_c}C -> Kelvin: {temp_k}{unit_k} (Expected: {expected_k})")
        return False
    
    return True


def test_wind_conversion():
    """Test wind speed unit conversion"""
    print("\n" + "="*60)
    print("TEST 5: Wind Speed Conversion")
    print("="*60 + "\n")
    
    test_wind_kmh = 10.0
    
    # Test km/h
    speed, unit = WindSpeedConverter.convert_wind_speed(test_wind_kmh, 'kmh')
    print(f"[TEST] {test_wind_kmh} km/h -> km/h: {speed}{unit}")
    
    # Test mph
    speed_mph, unit_mph = WindSpeedConverter.convert_wind_speed(test_wind_kmh, 'mph')
    expected_mph = test_wind_kmh * 0.621371
    if abs(speed_mph - expected_mph) < 0.01:
        print(f"[PASS] {test_wind_kmh} km/h -> mph: {speed_mph}{unit_mph}")
    else:
        print(f"[FAIL] {test_wind_kmh} km/h -> mph: {speed_mph}{unit_mph} (Expected: {expected_mph})")
        return False
    
    # Test m/s
    speed_ms, unit_ms = WindSpeedConverter.convert_wind_speed(test_wind_kmh, 'ms')
    expected_ms = test_wind_kmh / 3.6
    if abs(speed_ms - expected_ms) < 0.01:
        print(f"[PASS] {test_wind_kmh} km/h -> m/s: {speed_ms}{unit_ms}")
    else:
        print(f"[FAIL] {test_wind_kmh} km/h -> m/s: {speed_ms}{unit_ms} (Expected: {expected_ms})")
        return False
    
    return True


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("WEATHER APP - TEST SUITE")
    print("="*60)
    
    results = {}
    
    results["API Handler"] = test_api_handler()
    results["Weather Codes"] = test_weather_codes()
    results["Input Validation"] = test_validators()
    results["Temperature Conversion"] = test_temperature_conversion()
    results["Wind Conversion"] = test_wind_conversion()
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60 + "\n")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n[SUCCESS] All tests passed! The weather app is ready to use.")
        print("\nQuick start:")
        print("  CLI:  python beginner\\weather_cli.py")
        print("  GUI:  python advanced\\weather_gui.py")
        return 0
    else:
        print(f"\n[ERROR] {total - passed} test(s) failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
