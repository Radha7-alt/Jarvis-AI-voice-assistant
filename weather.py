def get_temp_san_marcos():
                    import requests
                    # San Marcos, TX approx lat/lon
                    lat, lon = 29.8833, -97.9414
                    url = "https://api.open-meteo.com/v1/forecast"
                    params = {"latitude": lat, "longitude": lon, "current_weather": "true"}
                    r = requests.get(url, params=params, timeout=10).json()
                    cw = r.get("current_weather")
                    if not cw:
                        return None
                    return cw["temperature"], cw.get("windspeed")