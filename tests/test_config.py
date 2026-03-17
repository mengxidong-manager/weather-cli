"""配置加载测试。"""

import os
from unittest.mock import patch

import pytest
import click

from weather_cli.config import get_api_key


def test_get_api_key_from_env() -> None:
    with patch.dict(os.environ, {"OPENWEATHERMAP_API_KEY": "my_key"}):
        assert get_api_key() == "my_key"


def test_get_api_key_missing_raises() -> None:
    with patch.dict(os.environ, {}, clear=True):
        os.environ.pop("OPENWEATHERMAP_API_KEY", None)
        with pytest.raises(click.ClickException):
            get_api_key()
