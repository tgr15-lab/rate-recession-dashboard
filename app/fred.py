"""Functions for fetching and cleaning economic data from the FRED API."""

import os

import requests
from dotenv import load_dotenv

load_dotenv()

FRED_URL = "https://api.stlouisfed.org/fred/series/observations"

SERIES = {
    "T10Y2Y": {
        "title": "10-Year minus 2-Year Treasury Spread",
        "units": "percentage points",
        "frequency": "daily",
        "link": "https://fred.stlouisfed.org/series/T10Y2Y",
    },
    "T10Y3M": {
        "title": "10-Year minus 3-Month Treasury Spread",
        "units": "percentage points",
        "frequency": "daily",
        "link": "https://fred.stlouisfed.org/series/T10Y3M",
    },
    "UNRATE": {
        "title": "Unemployment Rate",
        "units": "percent",
        "frequency": "monthly",
        "link": "https://fred.stlouisfed.org/series/UNRATE",
    },
    "CPIAUCSL": {
        "title": "Inflation (CPI, change from a year ago)",
        "units": "percent",
        "frequency": "monthly",
        "link": "https://fred.stlouisfed.org/series/CPIAUCSL",
    },
    "USREC": {
        "title": "NBER Recession Indicator",
        "units": "1 = recession, 0 = expansion",
        "frequency": "monthly",
        "link": "https://fred.stlouisfed.org/series/USREC",
    },
}


def parse_observations(response_data):
    """
    Converts FRED's JSON response into a clean list of observations.

    Params:
        response_data (dict): the parsed JSON that FRED returns.

    Returns:
        list of dicts like {"date": "2026-11-27", "value": 0.25}.
        Rows where FRED has no value (shown as ".") are dropped.
    """
    observations = []
    for row in response_data.get("observations", []):
        if row["value"] == ".":
            continue
        observations.append({"date": row["date"], "value": float(row["value"])})
    return observations


def fetch_series(series_id, start_date, units="lin"):
    """
    Fetches one FRED series starting from a given date.

    Params:
        series_id (str): a FRED series ID, like "T10Y2Y".
        start_date (str): the first date to include, as "YYYY-MM-DD".
        units (str): "lin" for normal values, or "pc1" for percent change from a year ago.

    Returns:
        list of observations (see parse_observations), or None if the API key
        is missing or the request fails. Never prints the request URL,
        because the URL contains the API key.
    """
    api_key = os.getenv("FRED_API_KEY")
    if not api_key:
        return None

    params = {
        "series_id": series_id,
        "api_key": api_key,
        "file_type": "json",
        "observation_start": start_date,
        "units": units,
    }

    try:
        response = requests.get(FRED_URL, params=params, timeout=10)
    except requests.exceptions.RequestException:
        return None

    if response.status_code != 200:
        return None

    return parse_observations(response.json())


if __name__ == "__main__":
    data = fetch_series("T10Y2Y", "2026-11-01")
    if data is None:
        print("Could not fetch data. Check your .env file and internet connection.")
    else:
        print("Fetched", len(data), "observations.")
        print("Latest:", data[-1])