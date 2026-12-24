from observe import piece4_air_quality, piece5_noaa_kp, piece6_monaco_weather


def test_piece4_air():
    r = piece4_air_quality()
    assert r["dataset"].startswith("Open-Meteo Air Quality")
    assert r["reading"]["pm2_5"] is not None
    assert r["reading"]["pm10"] is not None


def test_piece5_kp():
    r = piece5_noaa_kp()
    assert r["dataset"].startswith("NOAA SWPC")
    assert 0 <= r["reading"]["kp"] <= 9
    assert r["reading"]["time_tag"]


def test_piece6_monaco():
    r = piece6_monaco_weather()
    assert r["dataset"].startswith("Open-Meteo Forecast")
    assert -40 <= r["reading"]["temperature_c"] <= 50
    assert r["reading"]["wind_speed_kmh"] >= 0
