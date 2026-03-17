"""CLI 入口：定义 weather 命令组及子命令。"""

import click

from .api import APIError, WeatherClient
from .config import get_api_key
from .display import show_current, show_forecast


@click.group()
def cli() -> None:
    """天气查询命令行工具，基于 OpenWeatherMap API。"""


@cli.command()
@click.argument("city")
@click.option(
    "--units",
    type=click.Choice(["metric", "imperial", "standard"]),
    default="metric",
    show_default=True,
    help="温度单位：metric=摄氏度, imperial=华氏度, standard=开尔文",
)
def now(city: str, units: str) -> None:
    """查询 CITY 的当前天气。

    示例：weather now Beijing
    """
    client = WeatherClient(get_api_key())
    try:
        data = client.get_current_weather(city, units)
    except APIError as e:
        if e.status_code == 404:
            raise click.ClickException(f"找不到城市「{city}」，请检查城市名拼写。") from e
        raise click.ClickException(str(e)) from e
    show_current(data, units)


@cli.command()
@click.argument("city")
@click.option(
    "--days",
    type=click.IntRange(1, 5),
    default=3,
    show_default=True,
    help="预报天数（1–5）",
)
@click.option(
    "--units",
    type=click.Choice(["metric", "imperial", "standard"]),
    default="metric",
    show_default=True,
    help="温度单位",
)
def forecast(city: str, days: int, units: str) -> None:
    """查询 CITY 的天气预报。

    示例：weather forecast Shanghai --days 3
    """
    client = WeatherClient(get_api_key())
    try:
        data = client.get_forecast(city, days, units)
    except APIError as e:
        if e.status_code == 404:
            raise click.ClickException(f"找不到城市「{city}」，请检查城市名拼写。") from e
        raise click.ClickException(str(e)) from e
    show_forecast(data, units)
