"""API 客户端测试，使用 responses 库 mock HTTP 请求。"""

import pytest
import responses as rsps_lib

from weather_cli.api import APIError, WeatherClient

API_KEY = "test_key"
BASE = "https://api.openweathermap.org/data/2.5"

CURRENT_RESP = {
    "name": "Beijing",
    "sys": {"country": "CN"},
    "weather": [{"description": "晴"}],
    "main": {"temp": 20.0, "feels_like": 18.0, "humidity": 40},
    "wind": {"speed": 3.5},
}

FORECAST_RESP = {
    "city": {"name": "Shanghai", "country": "CN"},
    "list": [
        {
            "dt": 1700000000,
            "weather": [{"description": "多云"}],
            "main": {"temp": 15.0, "humidity": 60},
            "wind": {"speed": 2.0},
        }
    ],
}


@rsps_lib.activate
def test_get_current_weather() -> None:
    rsps_lib.add(rsps_lib.GET, f"{BASE}/weather", json=CURRENT_RESP, status=200)
    client = WeatherClient(API_KEY)
    data = client.get_current_weather("Beijing")
    assert data["name"] == "Beijing"
    assert data["main"]["temp"] == 20.0


@rsps_lib.activate
def test_get_forecast() -> None:
    rsps_lib.add(rsps_lib.GET, f"{BASE}/forecast", json=FORECAST_RESP, status=200)
    client = WeatherClient(API_KEY)
    data = client.get_forecast("Shanghai", days=1)
    assert data["city"]["name"] == "Shanghai"
    assert len(data["list"]) == 1


@rsps_lib.activate
def test_api_error_on_401() -> None:
    rsps_lib.add(
        rsps_lib.GET,
        f"{BASE}/weather",
        json={"message": "Invalid API key"},
        status=401,
    )
    client = WeatherClient("bad_key")
    with pytest.raises(APIError) as exc_info:
        client.get_current_weather("Beijing")
    assert exc_info.value.status_code == 401


@rsps_lib.activate
def test_api_error_on_404() -> None:
    rsps_lib.add(
        rsps_lib.GET,
        f"{BASE}/weather",
        json={"message": "city not found"},
        status=404,
    )
    client = WeatherClient(API_KEY)
    with pytest.raises(APIError) as exc_info:
        client.get_current_weather("NonExistentCity123")
    assert "404" in str(exc_info.value)
