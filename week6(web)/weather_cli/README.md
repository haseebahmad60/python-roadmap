# 🌦️ Weather CLI (Week 6, Day 1)

A command-line weather application built in Python that queries a real, public HTTP API to retrieve and display current weather statistics for any city.

## 🚀 How It Works
Instead of using a hardcoded city or a single URL, this tool leverages a professional **two-step API architecture**:
1. **Geocoding Step:** Resolves a user-provided city name (e.g., `Multan`) into precise latitude and longitude coordinates using the Open-Meteo Geocoding API.
2. **Weather Step:** Requests the current temperature and wind speed for those coordinates using the Open-Meteo Forecast API.

---

## 📖 Key API Concepts Demonstrated
- **HTTP client-server architecture**: Communicates with external servers using Python's `requests` library.
- **HTTP Method**: Performs `GET` requests to retrieve resources.
- **Query Parameters**: Uses a structured Python dictionary (`params`) to safely pass filters/arguments to the API.
- **Error & Timeout Handling**: Protects the program from hanging indefinitely using request timeouts (`timeout=5`) and cleanly catches network errors.
- **JSON Parsing**: Parses response payloads into standard Python dictionaries.

---

## 🛠️ Setup & Installation

### 1. Install Dependencies
Make sure you have python installed. Install the required `requests` library:
```bash
pip install -r requirements.txt
```

### 2. Run the Application
Run the script using python:
```bash
python main.py
```

---

## 🔌 APIs Used
- **Geocoding API:** `https://geocoding-api.open-meteo.com/v1/search`
- **Weather Forecast API:** `https://api.open-meteo.com/v1/forecast`
