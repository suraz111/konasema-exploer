import requests
from flask import Flask, jsonify, request, send_from_directory
import datetime

app = Flask(__name__, static_url_path='', static_folder='static')
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

@app.after_request
def add_header(r):
    r.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    r.headers["Pragma"] = "no-cache"
    r.headers["Expires"] = "0"
    return r

# Coordinates
LOCATIONS = {
    'Amalapuram': {'latitude': 16.5787, 'longitude': 82.0061},
    'Odalarevu': {'latitude': 16.4247, 'longitude': 81.9707}
}

# WMO Weather interpretation codes (https://open-meteo.com/en/docs)
def get_weather_description(code):
    weather_codes = {
        0: ("Clear sky", "clear"),
        1: ("Mainly clear", "clear"),
        2: ("Partly cloudy", "partly-cloudy"),
        3: ("Overcast", "cloudy"),
        45: ("Fog", "fog"),
        48: ("Depositing rime fog", "fog"),
        51: ("Light drizzle", "drizzle"),
        53: ("Moderate drizzle", "drizzle"),
        55: ("Dense drizzle", "drizzle"),
        56: ("Light freezing drizzle", "drizzle"),
        57: ("Dense freezing drizzle", "drizzle"),
        61: ("Slight rain", "rain"),
        63: ("Moderate rain", "rain"),
        65: ("Heavy rain", "rain"),
        66: ("Light freezing rain", "rain"),
        67: ("Heavy freezing rain", "rain"),
        71: ("Slight snow fall", "snow"),
        73: ("Moderate snow fall", "snow"),
        75: ("Heavy snow fall", "snow"),
        77: ("Snow grains", "snow"),
        80: ("Slight rain showers", "rain"),
        81: ("Moderate rain showers", "rain"),
        82: ("Violent rain showers", "rain"),
        85: ("Slight snow showers", "snow"),
        86: ("Heavy snow showers", "snow"),
        95: ("Thunderstorm", "thunderstorm"),
        96: ("Thunderstorm with slight hail", "thunderstorm"),
        99: ("Thunderstorm with heavy hail", "thunderstorm"),
    }
    return weather_codes.get(code, ("Unknown", "unknown"))

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/weather')
def get_weather():
    location_name = request.args.get('location')
    if location_name not in LOCATIONS:
        return jsonify({"error": "Invalid location"}), 400

    coords = LOCATIONS[location_name]
    
    # Open-Meteo API
    url = f"https://api.open-meteo.com/v1/forecast?latitude={coords['latitude']}&longitude={coords['longitude']}&current=temperature_2m,relative_humidity_2m,weather_code&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=auto"
    
    headers = {
        'User-Agent': 'KonaseemaWeatherApp/1.0'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data['current']
        daily = data['daily']
        
        current_code = current['weather_code']
        condition, _ = get_weather_description(current_code)
        
        forecast = []
        for i in range(len(daily['time'])):
            day_str = daily['time'][i]
            day_date = datetime.datetime.strptime(day_str, "%Y-%m-%d")
            # "Mon", "Tue" etc.
            day_name = day_date.strftime("%a")
            
            day_code = daily['weather_code'][i]
            _, icon_code = get_weather_description(day_code)
            
            forecast.append({
                "day": day_name,
                "high": int(round(daily['temperature_2m_max'][i])),
                "low": int(round(daily['temperature_2m_min'][i])),
                "icon_code": icon_code
            })
            
        payload = {
            "location": location_name,
            "current_temp": int(round(current['temperature_2m'])),
            "condition": condition,
            "humidity": int(round(current['relative_humidity_2m'])),
            "forecast": forecast[:7] # Ensure 7 days
        }
        
        return jsonify(payload)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

