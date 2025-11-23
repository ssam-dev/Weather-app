# Weather App

A comprehensive weather application with both command-line and graphical user interface versions. Built with Python and featuring real-time weather data from the Open-Meteo API.

## 📋 Project Structure

```
weather_app/
├── beginner/
│   └── weather_cli.py          # Command-line weather app
├── advanced/
│   └── weather_gui.py          # Graphical weather app
├── utils/
│   ├── api_handler.py          # Weather API integration
│   └── validators.py           # Input validation & unit conversion
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## ✨ Features

### Beginner Version (CLI)
- Command-line interface for easy weather queries
- Search weather by city name or location
- Display current weather conditions
- Show temperature, humidity, and wind speed
- Temperature unit conversion (Celsius, Fahrenheit, Kelvin)
- Wind speed unit conversion (km/h, mph, m/s, knots)
- Input validation and error handling
- Weather emoji icons for visual representation

### Advanced Version (GUI)
- Beautiful graphical user interface using Tkinter
- Modern tabbed interface
- Current weather display with detailed information
- 7-day weather forecast
- Search history for quick access to recent locations
- Unit preference settings (temperature and wind speed)
- Real-time weather updates
- Responsive and user-friendly design
- Weather condition icons and descriptions

## 🚀 Getting Started

### Installation

1. **Clone or download the project**
   ```bash
   cd weather_app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

#### Beginner Version (CLI)

Run the command-line app:

```bash
python beginner/weather_cli.py
```

**Menu Options:**
1. Get current weather for a location
2. Set temperature unit (C/F/K)
3. Set wind speed unit (kmh/mph/ms/kn)
4. Exit

**Example:**
```
🌤️  WEATHER APP - Command Line Interface

Options:
1. Get current weather for a location
2. Set temperature unit (C/F/K)
3. Set wind speed unit (kmh/mph/ms/kn)
4. Exit
------------------------------------------------------------
Enter your choice (1-4): 1

Enter location (city name or 'back' to return): London
🔍 Searching location... ✓
📡 Fetching weather data... ✓

============================================================
                 Weather for: London, United Kingdom
============================================================

⛅ Partly cloudy

Temperature: 15.2°C
Humidity: 72%
Wind Speed: 12.5 km/h
Wind Direction: NW (320°)

Coordinates: 51.5085, -0.1257
Timezone: Europe/London

============================================================
```

#### Advanced Version (GUI)

Run the graphical app:

```bash
python advanced/weather_gui.py
```

**Features:**
- Enter location in search box and click "Search" or press Enter
- Switch between "Current Weather", "7-Day Forecast", and "Settings" tabs
- Adjust temperature and wind speed units in Settings
- View recent searches in the history dropdown

## 🔧 Configuration

### Temperature Units
- **C**: Celsius (default)
- **F**: Fahrenheit
- **K**: Kelvin

### Wind Speed Units
- **kmh**: Kilometers per hour (default)
- **mph**: Miles per hour
- **ms**: Meters per second
- **kn**: Knots

## 📚 Key Concepts Covered

### API Integration
- OpenWeatherMap and Open-Meteo API integration
- JSON data parsing and handling
- HTTP request handling with error management

### User Input Handling
- Location validation
- Regex pattern matching
- User preference management
- Search history tracking

### GUI Design
- Tkinter framework for GUI development
- Tabbed interface with ttk.Notebook
- Responsive layout and widgets
- Status bar and real-time updates

### Error Handling
- Network error handling
- Invalid input validation
- Graceful error messages
- Try-catch error management

### Data Visualization
- Weather emoji icons (Unicode characters)
- Formatted text display
- Weather code interpretation
- Grid-based layout

### Unit Conversion
- Temperature conversion (C, F, K)
- Wind speed conversion (km/h, mph, m/s, knots)
- Formatted output with unit symbols

## 🌐 API Information

### Open-Meteo API
- **Base URL**: https://api.open-meteo.com/v1/forecast
- **Geocoding URL**: https://geocoding-api.open-meteo.com/v1/search
- **Free Tier**: Yes, no API key required
- **Rate Limit**: Generous for non-commercial use
- **Data Accuracy**: Real-time weather data

### API Endpoints Used

**Geocoding (Get Coordinates)**
```
GET https://geocoding-api.open-meteo.com/v1/search?name={location}&count=1
```

**Current Weather**
```
GET https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=...
```

**Forecast**
```
GET https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=...
```

## 📦 Dependencies

- **requests** (2.31.0): HTTP library for API calls
- **pillow** (10.1.0): Image processing library (for advanced features)

## 🎓 Learning Outcomes

By completing this project, you'll learn:

✅ API integration and JSON parsing  
✅ User input validation and sanitization  
✅ GUI design with Tkinter  
✅ Error handling and exception management  
✅ Unit conversion logic  
✅ Data visualization techniques  
✅ Code organization and modularity  
✅ Search history and data persistence (basic)  

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'requests'"
**Solution**: Install dependencies with `pip install -r requirements.txt`

### Issue: "Location not found"
**Solution**: Try using a more specific location (e.g., "London, UK" instead of just "London")

### Issue: GUI window doesn't appear
**Solution**: Ensure Tkinter is installed. On some systems, you may need: `pip install tk`

### Issue: API calls are slow
**Solution**: This is normal for the first call. Subsequent calls should be faster.

## 📝 Code Structure

### `utils/api_handler.py`
- `WeatherAPIHandler`: Main API handler class
- `WeatherCodeInterpreter`: Converts WMO weather codes to descriptions

### `utils/validators.py`
- `validate_location()`: Validates location input
- `TemperatureConverter`: Handles temperature unit conversions
- `WindSpeedConverter`: Handles wind speed unit conversions

### `beginner/weather_cli.py`
- `WeatherCLI`: Command-line interface implementation
- Menu-driven user interaction
- Formatted text display

### `advanced/weather_gui.py`
- `WeatherGUI`: Graphical interface implementation
- Tabbed interface with multiple views
- Real-time data updates

## 🔒 Best Practices Implemented

1. **Input Validation**: All user inputs are validated before processing
2. **Error Handling**: Comprehensive try-catch blocks with user-friendly messages
3. **Code Organization**: Modular design with separate utility modules
4. **Reusability**: Shared API and validation code between CLI and GUI
5. **Documentation**: Comprehensive docstrings and comments
6. **Security**: No sensitive data stored locally

## 🚀 Future Enhancements

- Weather alerts and notifications
- Data caching and persistence
- Multiple location tracking
- Weather comparison between cities
- Historical weather data
- Integration with calendar apps
- Mobile app version
- Dark mode theme
- Weather maps visualization

## 📄 License

This project is open source and available for educational purposes.

## 🙋 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Test with different locations
4. Verify internet connection

---

**Enjoy using the Weather App! 🌤️**
