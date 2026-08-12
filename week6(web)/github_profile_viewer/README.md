# GitHub Profile Viewer

A command-line tool that retrieves public profile information for any GitHub user using the GitHub REST API. This project demonstrates working with path parameters, custom headers, rate limiting, and robust error handling in Python.

## Features
- **Clean Architecture:** Separates API fetching logic from presentation logic.
- **Header Management:** Sends appropriate `Accept` headers to the GitHub API.
- **Rate Limit Inspection:** Extracts and displays rate limit usage and reset times from the API response headers.
- **Robust Exception Handling:** Gracefully handles timeouts, connection issues, user-not-found errors (`404`), and rate limits (`403`).
- **Defensive Parsing:** Handles optional JSON fields and replaces missing values (`null` or empty values) with readable fallbacks (e.g., "not provided").

## APIs Used
- **GitHub REST API (`/users/{username}`)**

## Installation
Clone or navigate to the project directory and install the dependencies:
```bash
pip install -r requirements.txt
```

## Usage
Run the script using Python:
```bash
python main.py
```

## Example Output
```text
whats your username ? haseebahmad60
Rate Limit: 59/60
Reset Time: 1786528940
Username: haseebahmad60
Name: haseeb je
Email: not provided
Followers: 1
Following: 4
Bio: not provided
Public Repos: 24
Profile URL: https://github.com/haseebahmad60
Created At: 2025-05-01T06:56:42Z
Updated At: 2026-07-26T09:19:03Z
```
