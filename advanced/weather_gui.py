#!/usr/bin/env python3
"""
Weather App - Graphical User Interface (Advanced Version)

A feature-rich graphical weather application with a user-friendly interface.

Features:
- Beautiful GUI with current weather display
- 7-day weather forecast
- Temperature unit conversion (C/F/K)
- Wind speed unit conversion (km/h, mph, m/s, knots)
- Search history
- Real-time weather updates
- Weather icons and visual elements
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.api_handler import WeatherAPIHandler, WeatherCodeInterpreter
from utils.validators import validate_location, TemperatureConverter, WindSpeedConverter


class WeatherGUI:
    """GUI application for weather app"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App - Advanced")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Configure style
        style = ttk.Style()
        style.theme_use("clam")
        
        # API Handler
        self.api_handler = WeatherAPIHandler()
        
        # User preferences
        self.temp_unit = tk.StringVar(value="C")
        self.wind_unit = tk.StringVar(value="kmh")
        self.search_history = []
        
        # Current location data
        self.current_location = None
        self.current_weather = None
        self.forecast_data = None
        
        # Setup UI
        self.setup_ui()
        self.center_window()
    
    def center_window(self):
        """Center window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Top control panel
        self.setup_control_panel(main_frame)
        
        # Notebook for tabbed interface
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Current weather tab
        current_tab = ttk.Frame(notebook)
        notebook.add(current_tab, text="Current Weather")
        self.setup_current_weather_tab(current_tab)
        
        # Forecast tab
        forecast_tab = ttk.Frame(notebook)
        notebook.add(forecast_tab, text="7-Day Forecast")
        self.setup_forecast_tab(forecast_tab)
        
        # Settings tab
        settings_tab = ttk.Frame(notebook)
        notebook.add(settings_tab, text="Settings")
        self.setup_settings_tab(settings_tab)
        
        # Status bar
        self.setup_status_bar(main_frame)
    
    def setup_control_panel(self, parent):
        """Setup the search and control panel"""
        control_frame = ttk.LabelFrame(parent, text="Location Search", padding=10)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Search input
        ttk.Label(control_frame, text="Enter Location:").pack(side=tk.LEFT, padx=5)
        
        self.location_entry = ttk.Entry(control_frame, width=30)
        self.location_entry.pack(side=tk.LEFT, padx=5)
        self.location_entry.bind("<Return>", lambda e: self.search_weather())
        
        # Search button
        search_btn = ttk.Button(control_frame, text="🔍 Search", command=self.search_weather)
        search_btn.pack(side=tk.LEFT, padx=5)
        
        # Recent searches dropdown
        ttk.Label(control_frame, text="Recent:").pack(side=tk.LEFT, padx=5)
        self.history_var = tk.StringVar()
        history_combo = ttk.Combobox(control_frame, textvariable=self.history_var, 
                                      width=20, state="readonly")
        history_combo.pack(side=tk.LEFT, padx=5)
        history_combo.bind("<<ComboboxSelected>>", self.load_from_history)
    
    def setup_current_weather_tab(self, parent):
        """Setup current weather display tab"""
        # Main display frame
        display_frame = ttk.Frame(parent)
        display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Location and condition
        location_frame = ttk.LabelFrame(display_frame, text="Current Conditions", padding=15)
        location_frame.pack(fill=tk.X, pady=5)
        
        self.location_label = ttk.Label(location_frame, text="Select a location", 
                                        font=("Arial", 16, "bold"))
        self.location_label.pack(pady=10)
        
        self.condition_label = ttk.Label(location_frame, text="", font=("Arial", 12))
        self.condition_label.pack(pady=5)
        
        # Weather details grid
        details_frame = ttk.LabelFrame(display_frame, text="Weather Details", padding=15)
        details_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Create grid of weather info
        self.weather_details = {}
        details = [
            ("Temperature", "temp"),
            ("Feels Like", "feels_like"),
            ("Humidity", "humidity"),
            ("Wind Speed", "wind_speed"),
            ("Wind Direction", "wind_direction"),
            ("Pressure", "pressure"),
        ]
        
        for i, (label, key) in enumerate(details):
            row = i // 2
            col = i % 2
            
            label_widget = ttk.Label(details_frame, text=f"{label}:", font=("Arial", 10, "bold"))
            label_widget.grid(row=row, column=col*2, sticky="w", padx=20, pady=10)
            
            value_widget = ttk.Label(details_frame, text="--", font=("Arial", 11))
            value_widget.grid(row=row, column=col*2+1, sticky="w", padx=20, pady=10)
            
            self.weather_details[key] = value_widget
        
        # Configure grid weight
        details_frame.columnconfigure(0, weight=1)
        details_frame.columnconfigure(1, weight=1)
    
    def setup_forecast_tab(self, parent):
        """Setup forecast display tab"""
        # Scrollable frame
        canvas = tk.Canvas(parent, bg="white")
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.forecast_frame = scrollable_frame
    
    def setup_settings_tab(self, parent):
        """Setup settings tab"""
        settings_frame = ttk.LabelFrame(parent, text="Unit Preferences", padding=15)
        settings_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Temperature unit
        ttk.Label(settings_frame, text="Temperature Unit:", font=("Arial", 10, "bold")).grid(
            row=0, column=0, sticky="w", pady=10)
        
        temp_frame = ttk.Frame(settings_frame)
        temp_frame.grid(row=0, column=1, sticky="w")
        
        for unit in ["C", "F", "K"]:
            ttk.Radiobutton(temp_frame, text=f"{unit} ({self.get_temp_name(unit)})", 
                            variable=self.temp_unit, value=unit,
                            command=self.update_display).pack(side=tk.LEFT, padx=10)
        
        # Wind speed unit
        ttk.Label(settings_frame, text="Wind Speed Unit:", font=("Arial", 10, "bold")).grid(
            row=1, column=0, sticky="w", pady=10)
        
        wind_frame = ttk.Frame(settings_frame)
        wind_frame.grid(row=1, column=1, sticky="w")
        
        for unit, label in [("kmh", "km/h"), ("mph", "mph"), ("ms", "m/s"), ("kn", "knots")]:
            ttk.Radiobutton(wind_frame, text=label, variable=self.wind_unit, 
                            value=unit, command=self.update_display).pack(side=tk.LEFT, padx=10)
        
        # Info text
        info_frame = ttk.LabelFrame(parent, text="Information", padding=15)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        info_text = scrolledtext.ScrolledText(info_frame, height=10, width=50, wrap=tk.WORD)
        info_text.pack(fill=tk.BOTH, expand=True)
        
        info_content = """Weather App - Advanced Version

Features:
• Real-time weather data from Open-Meteo API
• Current weather conditions and details
• 7-day weather forecast
• Flexible unit conversions
• Search history for quick access
• Responsive graphical interface

How to Use:
1. Enter a city name in the search box
2. Click "Search" or press Enter
3. View current weather conditions
4. Check the 7-day forecast
5. Adjust unit preferences in Settings

Data Source: Open-Meteo (Free weather API)
Accuracy: Real-time data updated frequently

Note: This app requires an internet connection."""
        
        info_text.insert(tk.END, info_content)
        info_text.config(state="disabled")
    
    def setup_status_bar(self, parent):
        """Setup status bar"""
        status_frame = ttk.Frame(parent)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = ttk.Label(status_frame, text="Ready", relief=tk.SUNKEN)
        self.status_label.pack(fill=tk.X)
    
    def update_status(self, message):
        """Update status bar message"""
        self.status_label.config(text=message)
        self.root.update()
    
    def get_temp_name(self, unit):
        """Get full name of temperature unit"""
        names = {"C": "Celsius", "F": "Fahrenheit", "K": "Kelvin"}
        return names.get(unit, unit)
    
    def search_weather(self):
        """Search for weather by location"""
        location_input = self.location_entry.get().strip()
        
        if not location_input:
            messagebox.showwarning("Input Error", "Please enter a location.")
            return
        
        # Validate input
        is_valid, error_msg = validate_location(location_input)
        if not is_valid:
            messagebox.showerror("Input Error", error_msg)
            return
        
        self.update_status("🔍 Searching location...")
        self.root.update()
        
        # Get coordinates
        coords = self.api_handler.get_coordinates(location_input)
        if not coords:
            messagebox.showerror("Location Error", 
                                f"Location '{location_input}' not found. Please try another location.")
            self.update_status("Location not found")
            return
        
        latitude, longitude, location_name = coords
        self.current_location = (latitude, longitude, location_name)
        
        # Add to history
        if location_name not in self.search_history:
            self.search_history.append(location_name)
            self.update_history_combo()
        
        # Fetch current weather
        self.update_status("📡 Fetching weather data...")
        self.root.update()
        
        current_weather = self.api_handler.get_current_weather(latitude, longitude)
        forecast_data = self.api_handler.get_forecast(latitude, longitude, 7)
        
        if not current_weather or not forecast_data:
            messagebox.showerror("API Error", "Failed to fetch weather data. Please try again.")
            self.update_status("Failed to fetch data")
            return
        
        self.current_weather = current_weather
        self.forecast_data = forecast_data
        
        # Update displays
        self.update_display()
        self.update_status(f"✓ Weather for {location_name} loaded")
    
    def update_display(self):
        """Update weather display with current data"""
        if not self.current_weather or not self.current_location:
            return
        
        current = self.current_weather.get("current", {})
        latitude, longitude, location_name = self.current_location
        
        # Update location label
        self.location_label.config(text=f"📍 {location_name}")
        
        # Get weather description
        weather_code = current.get("weather_code", 0)
        description, emoji = WeatherCodeInterpreter.get_description(weather_code)
        self.condition_label.config(text=f"{emoji} {description}")
        
        # Update weather details
        temp_celsius = current.get("temperature_2m", 0)
        temp, temp_symbol = TemperatureConverter.convert_temperature(temp_celsius, self.temp_unit.get())
        self.weather_details["temp"].config(text=f"{temp:.1f}{temp_symbol}")
        
        # Calculate "feels like" (simplified - just show actual temp)
        self.weather_details["feels_like"].config(text=f"{temp:.1f}{temp_symbol}")
        
        humidity = current.get("relative_humidity_2m", 0)
        self.weather_details["humidity"].config(text=f"{humidity}%")
        
        wind_kmh = current.get("wind_speed_10m", 0)
        wind_speed, wind_symbol = WindSpeedConverter.convert_wind_speed(wind_kmh, self.wind_unit.get())
        self.weather_details["wind_speed"].config(text=f"{wind_speed:.1f} {wind_symbol}")
        
        wind_direction = current.get("wind_direction_10m", 0)
        directions = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
                     "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
        direction_index = int((wind_direction + 11.25) / 22.5) % 16
        direction_text = directions[direction_index]
        self.weather_details["wind_direction"].config(text=f"{direction_text} ({wind_direction:.0f}°)")
        
        # Pressure (simplified display)
        self.weather_details["pressure"].config(text="--")
        
        # Update forecast display
        self.update_forecast_display()
    
    def update_forecast_display(self):
        """Update forecast display"""
        if not self.forecast_data:
            return
        
        # Clear existing widgets
        for widget in self.forecast_frame.winfo_children():
            widget.destroy()
        
        daily = self.forecast_data.get("daily", {})
        dates = daily.get("time", [])
        codes = daily.get("weather_code", [])
        temps_max = daily.get("temperature_2m_max", [])
        temps_min = daily.get("temperature_2m_min", [])
        precip = daily.get("precipitation_sum", [])
        wind_speeds = daily.get("wind_speed_10m_max", [])
        
        for i in range(min(7, len(dates))):
            self.display_forecast_day(i, dates[i], codes[i], temps_max[i], 
                                     temps_min[i], precip[i], wind_speeds[i])
    
    def display_forecast_day(self, day_num, date_str, code, temp_max, temp_min, precip, wind_max):
        """Display forecast for a single day"""
        # Parse date
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            date_display = date_obj.strftime("%a, %b %d")
        except:
            date_display = date_str
        
        # Create day frame
        day_frame = ttk.LabelFrame(self.forecast_frame, text=date_display, padding=10)
        day_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Get weather description
        description, emoji = WeatherCodeInterpreter.get_description(code)
        
        # Convert temperatures
        temp_max_conv, temp_max_symbol = TemperatureConverter.convert_temperature(
            temp_max, self.temp_unit.get())
        temp_min_conv, temp_min_symbol = TemperatureConverter.convert_temperature(
            temp_min, self.temp_unit.get())
        
        # Convert wind
        wind_conv, wind_symbol = WindSpeedConverter.convert_wind_speed(wind_max, self.wind_unit.get())
        
        # Display info
        info_text = f"{emoji} {description}\n"
        info_text += f"High: {temp_max_conv:.1f}{temp_max_symbol} | Low: {temp_min_conv:.1f}{temp_min_symbol}\n"
        info_text += f"Wind: {wind_conv:.1f} {wind_symbol} | Precipitation: {precip:.1f}mm"
        
        info_label = ttk.Label(day_frame, text=info_text, justify=tk.LEFT)
        info_label.pack(anchor="w")
    
    def update_history_combo(self):
        """Update search history dropdown"""
        # Find history combo in widget tree and update
        for widget in self.root.winfo_children():
            if isinstance(widget, ttk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, ttk.LabelFrame):
                        for subchild in child.winfo_children():
                            if isinstance(subchild, ttk.Combobox):
                                subchild["values"] = self.search_history
    
    def load_from_history(self, event=None):
        """Load weather from history selection"""
        if self.history_var.get():
            self.location_entry.delete(0, tk.END)
            self.location_entry.insert(0, self.history_var.get())
            self.search_weather()


def main():
    """Entry point"""
    root = tk.Tk()
    app = WeatherGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
