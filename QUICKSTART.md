# Weather App - Quick Start Guide

## ✅ Project Status
- **API**: Working ✓
- **CLI Version**: Ready ✓
- **GUI Version**: Ready ✓
- **All tests**: Passing ✓

---

## 🚀 Quick Start (2 steps)

### Step 1: Install Dependencies
Run this command in your terminal/PowerShell:

```powershell
pip install requests pillow
```

**Or if using Python from venv:**
```powershell
.\.venv\Scripts\python.exe -m pip install requests pillow
```

### Step 2: Run the App

#### CLI Version (Command Line):
```powershell
python beginner\weather_cli.py
```

#### GUI Version (Graphical):
```powershell
python advanced\weather_gui.py
```

---

## 📋 Features Summary

### CLI Version
- Search weather by city name
- Display current conditions
- Temperature unit conversion (C/F/K)
- Wind speed conversion (km/h, mph, m/s, knots)
- Menu-driven interface

### GUI Version
- Beautiful tabbed interface
- Current weather display
- 7-day forecast
- Search history
- Unit preferences
- Real-time updates

---

## 🧪 Testing

The app uses the **Open-Meteo API** (free, no key required).

**Test Locations:**
- London
- New York
- Tokyo
- Paris
- Sydney
- Toronto
- Any city name

---

## 💡 Example Usage (CLI)

```
WEATHER APP - Command Line Interface

Options:
1. Get current weather for a location
2. Set temperature unit (C/F/K)
3. Set wind speed unit (kmh/mph/ms/kn)
4. Exit

Enter your choice: 1

Enter location: London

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

---

## 🎨 GUI Features

- **Current Weather Tab**: Real-time weather display
- **Forecast Tab**: 7-day weather forecast
- **Settings Tab**: Customize units and view info
- **Search History**: Quick access to recent locations

---

## 📚 File Structure

```
weather_app/
├── beginner/
│   └── weather_cli.py           # CLI application
├── advanced/
│   └── weather_gui.py           # GUI application
├── utils/
│   ├── api_handler.py           # API integration
│   └── validators.py            # Validation & conversion
├── requirements.txt             # Dependencies
├── README.md                    # Full documentation
└── QUICKSTART.md               # This file
```

---

## 🔧 Troubleshooting

### "No module named 'requests'"
Install dependencies:
```powershell
pip install requests pillow
```

### "Location not found"
Try a more specific location:
- ✗ "London" → Sometimes fails
- ✓ "London, UK" → Works better
- ✓ "New York, USA" → Works better

### "GUI window won't open"
Make sure Tkinter is installed (comes with Python by default on Windows)

### "Slow API response"
This is normal for the first call. The API caches results.

---

## 📖 Learn More

See `README.md` for:
- Detailed API documentation
- Key concepts explained
- Future enhancements
- Contributing guidelines

---

## ✨ Ready to Go!

Your weather app is fully functional. Choose CLI or GUI and start using it!

**Have fun! 🌤️**
