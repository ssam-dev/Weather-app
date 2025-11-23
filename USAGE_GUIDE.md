# Weather App - Visual Usage Guide

## 🎯 Running the Weather App

### Option 1: CLI Version (Command Line)

```
$ python beginner\weather_cli.py

============================================================
WEATHER APP - Command Line Interface
============================================================

Options:
1. Get current weather for a location
2. Set temperature unit (C/F/K)
3. Set wind speed unit (kmh/mph/ms/kn)
4. Exit
------------------------------------------------------------
Enter your choice (1-4): 1

------------------------------------------------------------
Enter location (city name or 'back' to return): London

[*] Searching location... [OK]
[*] Fetching weather data... [OK]

============================================================
                 Weather for: London, England, United Kingdom
============================================================

Slight rain

Temperature: 6.4°C
Humidity: 81%
Wind Speed: 12.5 km/h
Wind Direction: NW (320°)

Coordinates: 51.5085, -0.1257
Timezone: Europe/London

============================================================
```

### Option 2: GUI Version (Graphical)

```
$ python advanced\weather_gui.py

[Opens a professional window with:]

┌─────────────────────────────────────────────────────────┐
│ Weather App - Advanced                              [_][□][X] │
├─────────────────────────────────────────────────────────┤
│ ┌─────────────────────────────────────────────────────┐ │
│ │ Location Search                                    │ │
│ │ Enter Location: [New York        ] 🔍 Search     │ │
│ │ Recent: [Choose a location ▼]                     │ │
│ └─────────────────────────────────────────────────────┘ │
│                                                         │
│ ┌─────────────────────────────────────────────────────┐ │
│ │ ├─ Current Weather ├─ 7-Day Forecast ├─ Settings │ │
│ │                                                    │ │
│ │ ┌──────────────────────────────────────────────┐  │ │
│ │ │ 📍 New York, USA                            │  │ │
│ │ │ CLOUDS - Partly cloudy                      │  │ │
│ │ │                                             │  │ │
│ │ │ Temperature:        22.5°C                  │  │ │
│ │ │ Feels Like:         22.5°C                  │  │ │
│ │ │ Humidity:           65%                     │  │ │
│ │ │ Wind Speed:         15.2 km/h               │  │ │
│ │ │ Wind Direction:     NE (45°)                │  │ │
│ │ │ Pressure:           --                      │  │ │
│ │ └──────────────────────────────────────────────┘  │ │
│ │                                                    │ │
│ │ Mon, Nov 22  CLOUDS - Partly cloudy             │ │
│ │ High: 25°C | Low: 18°C | Wind: 12 km/h          │ │
│ │                                                    │ │
│ │ Tue, Nov 23  RAIN - Moderate rain               │ │
│ │ High: 20°C | Low: 15°C | Wind: 18 km/h          │ │
│ └─────────────────────────────────────────────────────┘ │
│                                                         │
│ [Status: ✓ Weather for New York loaded]               │
└─────────────────────────────────────────────────────────┘
```

---

## 📱 CLI Menu Walkthrough

### Step 1: Choose Option 1 (Get Weather)
```
Enter your choice (1-4): 1
```

### Step 2: Enter a Location
```
Enter location (city name or 'back' to return): Tokyo
```

### Step 3: View Results
```
[*] Searching location... [OK]
[*] Fetching weather data... [OK]

Weather displayed with:
- Current temperature and condition
- Humidity percentage
- Wind speed and direction
- Coordinates and timezone
```

### Step 4: Return to Menu
```
Just press Enter or return to menu automatically
```

---

## 🎛️ Unit Conversion Examples

### Temperature Conversion (Option 2)
```
Current unit: Celsius
Available: C (Celsius), F (Fahrenheit), K (Kelvin)

Example conversion:
20°C = 68°F = 293.15K
```

### Wind Speed Conversion (Option 3)
```
Current unit: km/h
Available: kmh (km/h), mph (mph), ms (m/s), kn (knots)

Example conversion:
10 km/h = 6.21 mph = 2.78 m/s = 5.40 knots
```

---

## 🗺️ Test Locations You Can Try

```
Major Cities (Always Work):
- London, UK
- New York, USA
- Tokyo, Japan
- Paris, France
- Sydney, Australia
- Toronto, Canada
- Berlin, Germany
- Mumbai, India
- Shanghai, China
- Dubai, UAE

You can also try:
- City names alone: "Tokyo"
- Full addresses: "New York, United States"
- Search nearby cities if exact match fails
```

---

## 📊 Weather Condition Types

```
SUN         - Clear sky, mainly clear
CLOUDS      - Partly cloudy, overcast
FOG         - Foggy, misty
DRIZZLE     - Light precipitation
RAIN        - Moderate to heavy rain
SNOW        - Snow conditions
STORM       - Thunderstorm
```

---

## 🔧 Installation Checklist

```
☐ Python 3.7+ installed
☐ Navigate to weather app directory
☐ Run: pip install -r requirements.txt
☐ Wait for installation to complete
☐ Run: python test_weather_app.py
☐ All tests pass: YES ✓
☐ Ready to use!
```

---

## ⚡ Quick Command Reference

```powershell
# Install dependencies
pip install -r requirements.txt

# Run CLI version
python beginner\weather_cli.py

# Run GUI version
python advanced\weather_gui.py

# Run tests
python test_weather_app.py

# Check Python version
python --version

# List installed packages
pip list
```

---

## 🐛 Troubleshooting Guide

### Problem: "Location not found"
```
Solution 1: Try more specific location
  ✗ "Japan" → FAIL
  ✓ "Tokyo, Japan" → OK

Solution 2: Use alternative names
  ✗ "Roma" → Might fail
  ✓ "Rome, Italy" → OK

Solution 3: Try nearby major city
  If specific location fails, try larger nearby city
```

### Problem: "ModuleNotFoundError: No module named 'requests'"
```
Solution: Install dependencies
  pip install -r requirements.txt
  OR
  pip install requests pillow
```

### Problem: GUI doesn't open or crashes
```
Solution 1: Check Tkinter installation
  Tkinter usually comes with Python on Windows
  
Solution 2: Run CLI version instead
  python beginner\weather_cli.py

Solution 3: Check for errors
  python -c "import tkinter; print('OK')"
```

### Problem: Slow response time
```
Solution: This is normal
  First API call: 1-2 seconds (API response time)
  Subsequent calls: 100-500ms (cached)
  
  If still slow: Check internet connection
```

---

## 💡 Pro Tips

**Tip 1: Use Search History**
```
In GUI app, use the "Recent" dropdown to quickly select
previously searched locations without retyping
```

**Tip 2: Switch Units Easily**
```
CLI: Option 2 or 3 to change units
GUI: Settings tab to change units - updates live
```

**Tip 3: Different Location Formats**
```
These all work:
- London
- London, UK
- London, England
- London, United Kingdom

Try alternatives if one format fails
```

**Tip 4: Offline Reference**
```
Save this guide for offline reference
Weather codes and conversions don't need internet
```

---

## 📈 Feature Comparison

| Feature | CLI | GUI |
|---------|-----|-----|
| Current Weather | ✓ | ✓ |
| 7-Day Forecast | ✗ | ✓ |
| Unit Conversion | ✓ | ✓ |
| Search History | ✗ | ✓ |
| Settings Tab | ✗ | ✓ |
| Real-time Updates | ✗ | ✓ |
| Visual Design | Text | Modern |
| Terminal-friendly | ✓ | ✗ |
| Resource Usage | Low | Medium |

---

## 🎓 Learning from the Code

### To Learn API Integration
```
See: utils/api_handler.py
- HTTP requests with requests library
- JSON parsing
- Error handling
```

### To Learn Input Validation
```
See: utils/validators.py
- Regex pattern matching
- Error messages
- Unit conversion math
```

### To Learn CLI Design
```
See: beginner/weather_cli.py
- Menu-driven interface
- User input handling
- Formatted output
```

### To Learn GUI Design
```
See: advanced/weather_gui.py
- Tkinter widgets
- Tabbed interface
- Real-time updates
```

---

## 🚀 Next Steps

1. **Get it running**: Follow Quick Start guide
2. **Explore the code**: Read the source files
3. **Try all features**: Test both CLI and GUI
4. **Experiment**: Modify code to add features
5. **Share**: Show it to friends

---

## 📚 File Reference

```
QUICKSTART.md       - Get started in 2 steps
README.md          - Complete documentation
EXAMPLES.py        - Code examples
PROJECT_SUMMARY.md - Detailed project info
test_weather_app.py - Run tests
beginner/weather_cli.py - CLI app
advanced/weather_gui.py - GUI app
```

---

## ✨ You're All Set!

Your weather app is ready to use. Choose CLI or GUI and start exploring! 🌤️

For questions, check the documentation files or review the code comments.

**Happy coding!**
