# 🌴 Konaseema Explorer & Live Weather App

A modern, full-stack weather dashboard and tourism guide for the picturesque **Konaseema** region in Andhra Pradesh, India — focusing on **Amalapuram** and **Odalarevu**.

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![JavaScript](https://img.shields.io/badge/Vanilla-JavaScript-F7DF1E.svg)
![Leaflet](https://img.shields.io/badge/Maps-Leaflet.js-brightgreen.svg)

---

## ✨ Features

- 🌤️ **Live Weather & 7-Day Forecast**: Real-time temperature, humidity, weather conditions, and high/low 7-day forecasts powered by Open-Meteo API.
- 🔄 **Fail-Safe Client & Server Architecture**: Automatic client-side fallback to direct API fetching if local backend is starting up or unreachable.
- 🌐 **Bilingual Support (English & Telugu)**: Full toggleable localization across all UI elements, place names, descriptions, and weather conditions.
- 🗺️ **Interactive Precipitation Radar**: Real-time live precipitation radar map with Leaflet.js and RainViewer API.
- 🏛️ **Curated Famous Places Guide**:
  - **Temples**: Appanapalli Sri Bala Balaji Temple, Ainavilli Siddhi Vinayaka Temple, and Muramalla Sri Veereswara Swamy Temple.
  - **Nature & Sightseeing**: Scenic Konaseema backwaters and coconut groves.
  - **Shopping & Malls**: KVR Shopping Mall, CMR Shopping Mall, and South India Shopping Mall.
  - **Local Dishes & Delicacies**: Godavari Pulasa Fish Curry, Atreyapuram Pootharekulu, Authentic Andhra Thali, and Gongura Mutton.
  - **Food & Cafes**: Sri Kanya Comforts, Hotel Vishnu Sri, Nivvaas Arka, ABCD Food Court, Bob's Cafe, Barkaas Mandi, Ganapathi Restaurant, KFC, and Cafe Coffee Day.
  - **Beaches**: Odalarevu Beach, Bendamurlanka Beach, and coastal seafood stalls.
- 📍 **Interactive Embedded Maps**: Integrated individual interactive Leaflet map and Google Maps navigation button for every tourist location.
- 🖼️ **Local High-Resolution Photography**: Optimized local asset storage ensuring fast, offline-ready image rendering without hotlinking issues.
- 🎨 **Glassmorphism UI Theme**: High-contrast, responsive modern layout with warm aesthetic color palettes and smooth animations.

---

## 🏗️ Project Structure

```text
konaseema-explorer/
├── .gitignore               # Git ignore patterns
├── LICENSE                  # MIT License
├── README.md                # Project documentation & API guide
├── requirements.txt         # Python package dependencies
├── run.py                   # Production server entrypoint (Waitress WSGI)
├── start_server.bat         # 1-click Windows server launch script
├── app.py                   # Flask backend API & routing
└── static/                  # Frontend assets
    ├── images/              # Local high-res photography for all 23 tourist locations
    ├── index.html           # Single-page UI template
    ├── places.js            # Location data & bilingual descriptions
    ├── script.js            # Dynamic UI logic, API fetchers & map handlers
    ├── style.css            # Glassmorphism styling & animations
    └── wavy-background.js   # Canvas ambient visual effects
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- Git

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Create and activate a virtual environment (recommended)**:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🏃 Running the Application

### Option 1: 1-Click Launch (Windows)
Double-click `start_server.bat`. It will start the server and automatically launch `http://127.0.0.1:5000` in your default browser.

### Option 2: Production Server (Waitress WSGI)
```bash
python run.py
```

### Option 3: Development Server (Flask)
```bash
python -m weather_app.app
```

Navigate to **`http://127.0.0.1:5000`** in your browser.

---

## 🔌 API Reference

### Get Weather Data
```http
GET /api/weather?location=<Amalapuram|Odalarevu>
```

#### Example Response
```json
{
  "location": "Amalapuram",
  "current_temp": 32,
  "condition": "Overcast",
  "humidity": 66,
  "forecast": [
    {
      "day": "Fri",
      "high": 33,
      "low": 28,
      "icon_code": "thunderstorm"
    },
    ...
  ]
}
```

---

## 🛠️ Built With

- **Backend**: Python 3, Flask, Waitress WSGI, Requests
- **Frontend**: Vanilla JavaScript (ES6+), HTML5, CSS3 Glassmorphism
- **Mapping & GIS**: Leaflet.js, OpenStreetMap, RainViewer Radar API
- **Weather Provider**: Open-Meteo Free Weather API
- **Fonts**: Google Fonts (Outfit)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
