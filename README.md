# Rate and Recession Dashboard

![Python application](https://github.com/tgr15-lab/rate-recession-dashboard/actions/workflows/python-app.yml/badge.svg)

A web app that pulls official economic data from FRED (Federal Reserve Bank of St. Louis) and shows, in one sentence and a few charts, whether common recession warning signs are present. Its headline is the yield curve: whether the 10-year Treasury yield has fallen below the 2-year yield.

**Live site:** https://rate-recession-dashboard.onrender.com

Built by Teddy Roberts and Lucas Suarez for the Freestyle Project in an intro Python course at Georgetown University.

## Features

- **Inversion status:** says whether the yield curve is inverted, with the latest 10-year minus 2-year and 10-year minus 3-month spreads and their dates.
- **Spread chart:** both spreads over time, with a dashed line at zero and gray bands for past U.S. recessions (NBER).
- **Date picker:** choose any start date from 1980-01-01 to today. Invalid dates show a message instead of an error.
- **Latest readings:** the current spreads, unemployment rate, and inflation rate, each with its own date.
- **Inversion history:** every inversion of 10 days or longer in the chosen period, with start, end, and length.
- **Indicators page:** unemployment and inflation charts with recession shading.
- **About page:** plain-language explanations of each indicator.
- **JSON endpoint:** the latest status as data at `/api/status.json`.

## Data sources

All data comes from the [FRED API](https://fred.stlouisfed.org/docs/api/fred/series_observations.html):

| Series | Description | Frequency |
| --- | --- | --- |
| [T10Y2Y](https://fred.stlouisfed.org/series/T10Y2Y) | 10-year minus 2-year Treasury spread | Daily |
| [T10Y3M](https://fred.stlouisfed.org/series/T10Y3M) | 10-year minus 3-month Treasury spread | Daily |
| [UNRATE](https://fred.stlouisfed.org/series/UNRATE) | Unemployment rate | Monthly |
| [CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL) | Consumer Price Index, shown as percent change from a year ago | Monthly |
| [USREC](https://fred.stlouisfed.org/series/USREC) | NBER recession indicator | Monthly |

## Setup

### 1. Get the code

Clone the repository with GitHub Desktop, or from the command line:

```sh
git clone https://github.com/tgr15-lab/rate-recession-dashboard.git
cd rate-recession-dashboard
```

### 2. Get a FRED API key

Create a free account and request a key at https://fredaccount.stlouisfed.org/apikeys. The key is free and takes about a minute.

### 3. Create a `.env` file

In the main project folder, create a file named `.env` with these two lines:

```
FRED_API_KEY="your_fred_api_key_here"
SECRET_KEY="any_random_phrase"
```

`FRED_API_KEY` authenticates each FRED request. `SECRET_KEY` is used by Flask for the flash messages. The `.env` file is listed in `.gitignore`, so it is never committed. Never put a real key in the code or in this README.

### 4. Create and activate a virtual environment (Anaconda)

```sh
conda create -n recession-env python=3.11
conda activate recession-env
```

### 5. Install dependencies (Pip)

```sh
pip install -r requirements.txt
```

## Usage

### Run the web app

```sh
flask --app web_app run
```

Then open http://127.0.0.1:5000 in your browser. Press `Ctrl + C` to stop the server.

### Try the data layer on its own

```sh
python -m app.fred
```

This fetches recent T10Y2Y data and prints the latest observation, which is a quick way to confirm your API key works.

## Testing

Run the automated tests with Pytest:

```sh
pytest
```

Most tests use small hand-written sample data, so they need no internet connection and no API key. A few tests call the live FRED API; they run on your computer but are skipped on GitHub Actions, which sets the `CI` environment variable to `true`.

GitHub Actions runs the tests on every push and pull request (see `.github/workflows/python-app.yml`).

## Deployment (Render)

The live site runs on a free Render web service:

1. On [Render](https://render.com), create a new **Web Service** from this GitHub repository, using the `main` branch.
2. **Build command:** `pip install -r requirements.txt`
3. **Start command:** `gunicorn "web_app:create_app()"`
4. Under **Environment**, add `FRED_API_KEY` and `SECRET_KEY` (without quotation marks).

Render redeploys automatically whenever `main` changes. On the free tier, the app pauses after 15 minutes without visitors, so the first visit after a pause can take about a minute to load.

## Project structure

```
app/
    fred.py          Fetches and cleans FRED data; defines the series
    indicators.py    Inversion status, inversion history, recession periods
    dates.py         Default and validated start dates, date formatting
    charts.py        Plotly line charts
web_app/
    __init__.py      Creates the Flask app
    routes/          Dashboard, About, Indicators, and JSON routes
    templates/       Jinja templates with Bootstrap
test/                Pytest tests
```

## License

[MIT](LICENSE)

This app reports public data for educational purposes. It is not investment advice.