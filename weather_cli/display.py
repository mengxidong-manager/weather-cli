"""使用 Rich 格式化天气数据输出。"""

from datetime import datetime
from typing import Any

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich import box

console = Console()

UNIT_SYMBOL: dict[str, str] = {
    "metric": "°C",
    "imperial": "°F",
    "standard": "K",
}


def _unit(units: str) -> str:
    return UNIT_SYMBOL.get(units, "°C")


def get_weather_emoji(weather_id: int) -> str:
    """根据 OpenWeatherMap 天气 ID 返回对应 emoji。

    Args:
        weather_id: OpenWeatherMap 天气条件 ID。

    Returns:
        对应的 emoji 字符串。
    """
    if 200 <= weather_id < 300:
        return "⛈️"
    elif 300 <= weather_id < 400:
        return "🌦️"
    elif 500 <= weather_id < 600:
        return "🌧️"
    elif 600 <= weather_id < 700:
        return "❄️"
    elif 700 <= weather_id < 800:
        return "🌫️"
    elif weather_id == 800:
        return "☀️"
    elif weather_id == 801:
        return "🌤️"
    elif 802 <= weather_id <= 804:
        return "☁️"
    return "🌈"


def show_current(data: dict[str, Any], units: str = "metric") -> None:
    """打印当前天气信息（Panel 格式）。

    Args:
        data: OpenWeatherMap current weather 响应数据。
        units: 单位制。
    """
    city = data["name"]
    country = data["sys"]["country"]
    weather_id = data["weather"][0]["id"]
    desc = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    u = _unit(units)
    wind_unit = "m/s" if units != "imperial" else "mph"
    emoji = get_weather_emoji(weather_id)

    content = Text()
    content.append(f"  {emoji}  ", style="bold")
    content.append(f"{city}, {country}\n", style="bold cyan")
    content.append(f"  {desc}\n", style="yellow")
    content.append(f"  🌡️  {temp}{u}", style="bold")
    content.append(f"（体感 {feels}{u}）\n", style="dim")
    content.append(f"  💧 湿度：{humidity}%\n")
    content.append(f"  💨 风速：{wind} {wind_unit}\n")

    console.print(Panel(content, expand=False))


def show_forecast(data: dict[str, Any], units: str = "metric") -> None:
    """打印天气预报表格。

    Args:
        data: OpenWeatherMap forecast 响应数据。
        units: 单位制。
    """
    city = data["city"]["name"]
    country = data["city"]["country"]
    u = _unit(units)

    table = Table(
        title=f"{city}, {country} 天气预报",
        box=box.ROUNDED,
        show_lines=True,
    )
    table.add_column("时间", style="cyan", no_wrap=True)
    table.add_column("天气", style="yellow")
    table.add_column("温度", justify="right")
    table.add_column("湿度", justify="right")
    table.add_column("风速", justify="right")

    for item in data["list"]:
        dt = datetime.fromtimestamp(item["dt"]).strftime("%m-%d %H:%M")
        weather_id = item["weather"][0]["id"]
        desc = item["weather"][0]["description"]
        emoji = get_weather_emoji(weather_id)
        temp = f"{item['main']['temp']}{u}"
        humidity = f"{item['main']['humidity']}%"
        wind_unit = "m/s" if units != "imperial" else "mph"
        wind = f"{item['wind']['speed']} {wind_unit}"
        table.add_row(dt, f"{emoji} {desc}", temp, humidity, wind)

    console.print(table)
