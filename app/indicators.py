"""Functions that interpret FRED observations, such as whether the yield curve is inverted."""

from datetime import date


def latest_observation(observations):
    """
    Returns the most recent observation, or None if the list is empty.

    FRED returns observations oldest first, so the latest one is the last item.
    """
    if not observations:
        return None
    return observations[-1]


def is_inverted(value):
    """Returns True if a yield spread is below zero (inverted), otherwise False."""
    return value < 0


def inversion_status(series_id, observations):
    """
    Builds the inversion verdict shown on the dashboard.

    Returns:
        dict with series_id, date, value, and inverted (True or False),
        or None if there are no observations.
    """
    latest = latest_observation(observations)
    if latest is None:
        return None
    return {
        "series_id": series_id,
        "date": latest["date"],
        "value": latest["value"],
        "inverted": is_inverted(latest["value"]),
    }


def inversion_periods(observations, min_days=10):
    """
    Finds each stretch where the yield spread stayed below zero.

    Params:
        observations (list): spread observations, oldest first.
        min_days (int): shorter stretches are left out, since brief dips are noise.

    Returns:
        list of dicts like {"start": "2022-07-06", "end": "2024-08-26", "days": 783}, newest first.
        "end" is None if the inversion is still going on at the latest reading.
        "days" counts calendar days from start to end (or to the latest reading), inclusive.
    """
    runs = []
    start = None
    last_inverted = None
    for obs in observations:
        if is_inverted(obs["value"]):
            if start is None:
                start = obs["date"]
            last_inverted = obs["date"]
        elif start is not None:
            runs.append({"start": start, "end": last_inverted})
            start = None
    if start is not None:
        runs.append({"start": start, "end": None})

    periods = []
    for run in runs:
        last_day = run["end"] or observations[-1]["date"]
        days = (date.fromisoformat(last_day) - date.fromisoformat(run["start"])).days + 1
        if days >= min_days:
            periods.append({"start": run["start"], "end": run["end"], "days": days})

    periods.reverse()
    return periods


def recession_periods(observations):
    """
    Finds each recession in a USREC series (1 = recession, 0 = expansion).

    Returns:
        list of dicts like {"start": "2020-02-01", "end": "2020-05-01"}.
        "end" is the first month back in expansion, so a shaded band covers the whole recession.
        If the series ends during a recession, "end" is the last date.
    """
    periods = []
    start = None
    for obs in observations:
        if obs["value"] == 1 and start is None:
            start = obs["date"]
        elif obs["value"] == 0 and start is not None:
            periods.append({"start": start, "end": obs["date"]})
            start = None
    if start is not None:
        periods.append({"start": start, "end": observations[-1]["date"]})
    return periods