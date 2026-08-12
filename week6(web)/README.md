# Week 6: HTTP and API Clients

Week 6 introduces HTTP requests and public JSON APIs through two command-line projects.

## Projects

### Weather CLI

Converts a city name to coordinates with Open-Meteo's geocoding API, then retrieves current temperature, wind speed, and a weather code from the forecast API.

### GitHub Profile Viewer

Requests public user data from the GitHub REST API and displays selected profile fields together with rate-limit headers.

## Setup

Each project has its own dependency file. From either project directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Concepts practiced

- HTTP `GET` requests with `requests`
- Path and query parameters
- Request and response headers
- Status-code handling
- Network timeouts and exception handling
- JSON parsing with missing or optional fields
- Separating request logic from terminal output

## Limitations

- Both programs are interactive command-line exercises.
- API responses are not cached and there are no automated tests yet.
- The GitHub viewer uses unauthenticated public requests, so standard public rate limits apply.
