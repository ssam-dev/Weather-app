"""
Input Validation Module
Provides functions for validating user input
"""

import re
from typing import Optional, Tuple


def validate_location(location: str) -> Tuple[bool, str]:
    """
    Validate user location input
    
    Args:
        location: User input location string
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not location:
        return False, "Location cannot be empty."
    
    location = location.strip()
    
    if len(location) < 2:
        return False, "Location must be at least 2 characters long."
    
    if len(location) > 100:
        return False, "Location is too long (max 100 characters)."
    
    # Allow letters, numbers, spaces, hyphens, apostrophes, and commas
    if not re.match(r"^[a-zA-Z0-9\s\-',]*$", location):
        return False, "Location contains invalid characters."
    
    return True, ""


def validate_temperature_unit(unit: str) -> Tuple[bool, str]:
    """
    Validate temperature unit input
    
    Args:
        unit: Temperature unit ('C', 'F', 'K')
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    valid_units = {'C', 'F', 'K', 'c', 'f', 'k'}
    
    if unit.strip().upper() not in valid_units:
        return False, f"Invalid temperature unit. Use 'C' (Celsius), 'F' (Fahrenheit), or 'K' (Kelvin)."
    
    return True, ""


def validate_wind_speed_unit(unit: str) -> Tuple[bool, str]:
    """
    Validate wind speed unit input
    
    Args:
        unit: Wind speed unit ('kmh', 'mph', 'ms')
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    valid_units = {'kmh', 'mph', 'ms', 'kn'}
    
    if unit.strip().lower() not in valid_units:
        return False, f"Invalid wind speed unit. Use 'kmh', 'mph', 'ms', or 'kn'."
    
    return True, ""


class TemperatureConverter:
    """
    Handles temperature conversions between Celsius, Fahrenheit, and Kelvin
    """
    
    @staticmethod
    def celsius_to_fahrenheit(celsius: float) -> float:
        """Convert Celsius to Fahrenheit"""
        return (celsius * 9/5) + 32
    
    @staticmethod
    def celsius_to_kelvin(celsius: float) -> float:
        """Convert Celsius to Kelvin"""
        return celsius + 273.15
    
    @staticmethod
    def convert_temperature(temp_celsius: float, target_unit: str) -> Tuple[float, str]:
        """
        Convert temperature from Celsius to target unit
        
        Args:
            temp_celsius: Temperature in Celsius
            target_unit: Target unit ('C', 'F', 'K')
            
        Returns:
            Tuple of (converted_temperature, unit_symbol)
        """
        target_unit = target_unit.upper()
        
        if target_unit == 'C':
            return temp_celsius, '°C'
        elif target_unit == 'F':
            return TemperatureConverter.celsius_to_fahrenheit(temp_celsius), '°F'
        elif target_unit == 'K':
            return TemperatureConverter.celsius_to_kelvin(temp_celsius), 'K'
        else:
            return temp_celsius, '°C'


class WindSpeedConverter:
    """
    Handles wind speed conversions between different units
    """
    
    # All conversions based on km/h
    @staticmethod
    def kmh_to_mph(kmh: float) -> float:
        """Convert km/h to mph"""
        return kmh * 0.621371
    
    @staticmethod
    def kmh_to_ms(kmh: float) -> float:
        """Convert km/h to m/s"""
        return kmh / 3.6
    
    @staticmethod
    def kmh_to_knots(kmh: float) -> float:
        """Convert km/h to knots"""
        return kmh / 1.852
    
    @staticmethod
    def convert_wind_speed(speed_kmh: float, target_unit: str) -> Tuple[float, str]:
        """
        Convert wind speed from km/h to target unit
        
        Args:
            speed_kmh: Wind speed in km/h
            target_unit: Target unit ('kmh', 'mph', 'ms', 'kn')
            
        Returns:
            Tuple of (converted_speed, unit_symbol)
        """
        target_unit = target_unit.lower()
        
        if target_unit == 'kmh':
            return speed_kmh, 'km/h'
        elif target_unit == 'mph':
            return WindSpeedConverter.kmh_to_mph(speed_kmh), 'mph'
        elif target_unit == 'ms':
            return WindSpeedConverter.kmh_to_ms(speed_kmh), 'm/s'
        elif target_unit == 'kn':
            return WindSpeedConverter.kmh_to_knots(speed_kmh), 'kn'
        else:
            return speed_kmh, 'km/h'
