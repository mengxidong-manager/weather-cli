"""OpenWeatherMap API 客户端。"""

from typing import Any

import requests

BASE_URL = "https://api.openweathermap.org/data/2.5"


class APIError(Exception):
    """OpenWeatherMap API 请求错误。"""

    def __init__(self, message: str, status_code: int = 0) -> None:
        super().__init__(message)
        self.status_code = status_code


class WeatherClient:
    """OpenWeatherMap API 客户端。

    Args:
        api_key: OpenWeatherMap API key。
    """

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key
        self.session = requests.Session()

    def _get(self, endpoint: str, params: dict[str, Any]) -> dict[str, Any]:
        """发送 GET 请求并返回 JSON 响应。

        Args:
            endpoint: API 端点路径（不含 base URL）。
            params: 查询参数。

        Returns:
            解析后的 JSON 响应数据。

        Raises:
            APIError: 请求失败或 API 返回错误时。
        """
        params["appid"] = self.api_key
        try:
            resp = self.session.get(f"{BASE_URL}/{endpoint}", params=params, timeout=10)
        except requests.RequestException as e:
            raise APIError(f"网络请求失败：{e}") from e

        if not resp.ok:
            try:
                msg = resp.json().get("message", resp.reason)
            except Exception:
                msg = resp.reason
            raise APIError(f"API 错误 ({resp.status_code})：{msg}", resp.status_code)

        return resp.json()  # type: ignore[no-any-return]

    def get_current_weather(self, city: str, units: str = "metric") -> dict[str, Any]:
        """查询城市当前天气。

        Args:
            city: 城市名称（英文或中文）。
            units: 单位制，metric（摄氏度）/ imperial（华氏度）/ standard（开尔文）。

        Returns:
            OpenWeatherMap current weather 响应数据。
        """
        return self._get("weather", {"q": city, "units": units, "lang": "zh_cn"})

    def get_forecast(
        self, city: str, days: int = 5, units: str = "metric"
    ) -> dict[str, Any]:
        """查询城市天气预报（每 3 小时一条，最多 5 天）。

        Args:
            city: 城市名称。
            days: 预报天数，1–5。
            units: 单位制。

        Returns:
            OpenWeatherMap forecast 响应数据。
        """
        cnt = min(days * 8, 40)  # 每天 8 条（每 3 小时）
        return self._get(
            "forecast", {"q": city, "units": units, "lang": "zh_cn", "cnt": cnt}
        )
