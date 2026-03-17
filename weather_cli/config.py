"""配置管理：从 .env 文件加载环境变量。"""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")


def get_api_key() -> str:
    """获取 OpenWeatherMap API key。

    Returns:
        API key 字符串。

    Raises:
        SystemExit: 未设置 API key 时退出并提示用户。
    """
    key = os.getenv("OPENWEATHERMAP_API_KEY", "")
    if not key:
        import click

        raise click.ClickException(
            "未找到 API key。请在 .env 文件中设置 OPENWEATHERMAP_API_KEY。\n"
            "参考 .env.example 文件。"
        )
    return key
