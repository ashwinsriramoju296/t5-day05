"""Track 5 observation, day 5: live system checks.

Each piece calls a real public API and returns the reading it observed.
No simulated reading.
"""
import json
import urllib.request

AIR_URL = ("https://air-quality-api.open-meteo.com/v1/air-quality"
           "?latitude=29.3759&longitude=47.9774&hourly=pm10,pm2_5&forecast_days=1")
KPI_URL = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"
METEO_URL = ("https://api.open-meteo.com/v1/forecast?latitude=43.7384&longitude=7.4246"
             "&current=temperature_2m,wind_speed_10m&timezone=Europe/Monaco")


def _get(url, timeout=25):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.load(r)


def piece4_air_quality():
    """Piece 4: Open-Meteo air quality for Kuwait."""
    data = _get(AIR_URL)
    h = data["hourly"]
    idx = len(h["pm2_5"]) - 1
    reading = {
        "pm2_5": h["pm2_5"][idx],
        "pm10": h["pm10"][idx],
        "time": h["time"][idx],
    }
    change = "pm2.5 %.1f, pm10 %.1f at %s" % (reading["pm2_5"], reading["pm10"], reading["time"])
    return {
        "dataset": "Open-Meteo Air Quality API",
        "system": "https://air-quality-api.open-meteo.com",
        "reading": reading,
        "change_observed": change,
        "risk": "respiratory health of Kuwait residents on high-particulate days",
        "chief_decision": "issue outdoor activity advisory when pm2.5 > 35",
    }


def piece5_noaa_kp():
    """Piece 5: NOAA planetary K index."""
    data = _get(KPI_URL)
    last = data[-1]
    reading = {
        "time_tag": last["time_tag"],
        "kp": float(last["Kp"]),
        "a_running": last.get("a_running"),
        "station_count": last.get("station_count"),
    }
    change = "Kp %.2f at %s (storm level)" % (reading["kp"], reading["time_tag"])
    return {
        "dataset": "NOAA SWPC Planetary K-index",
        "system": "https://services.swpc.noaa.gov",
        "reading": reading,
        "change_observed": change,
        "risk": "GPS and satellite comms degradation over Gulf",
        "chief_decision": "delay non-critical satellite ops when Kp >= 5",
    }


def piece6_monaco_weather():
    """Piece 6: Open-Meteo current weather for Monaco (EU)."""
    data = _get(METEO_URL)
    c = data["current"]
    reading = {
        "temperature_c": c["temperature_2m"],
        "wind_speed_kmh": c["wind_speed_10m"],
        "time": c["time"],
    }
    change = "temp %.1f C, wind %.1f km/h at %s" % (reading["temperature_c"], reading["wind_speed_kmh"], reading["time"])
    return {
        "dataset": "Open-Meteo Forecast API (current weather)",
        "system": "https://api.open-meteo.com",
        "reading": reading,
        "change_observed": change,
        "risk": "outdoor event and marine safety in Monaco (EU)",
        "chief_decision": "go for outdoor events when wind < 25 km/h",
    }
