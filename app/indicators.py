"""Functions that interpret FRED observations, such as whether the yield curve is inverted."""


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