# Weather CLI

天气查询命令行工具，基于 OpenWeatherMap API，支持当前天气与多日预报。

## 功能

- 查询任意城市的实时天气（温度、体感温度、湿度、风速）
- 查询 1–5 天天气预报（表格展示）
- 支持摄氏度 / 华氏度 / 开尔文
- 中文天气描述 + emoji 图标
- Rich 终端美化输出

## 技术栈

| 库 | 用途 |
|---|---|
| [Click](https://click.palletsprojects.com/) | CLI 框架 |
| [Rich](https://github.com/Textualize/rich) | 终端美化输出 |
| [Requests](https://requests.readthedocs.io/) | HTTP 客户端 |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | 环境变量管理 |

## 安装

**前置条件**：Python 3.9+，[OpenWeatherMap API key](https://openweathermap.org/api)

```bash
# 克隆仓库
git clone https://github.com/mengxidong-manager/weather-cli.git
cd weather-cli

# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -e ".[dev]"

# 配置 API key
cp .env.example .env
# 编辑 .env，填入你的 OPENWEATHERMAP_API_KEY
```

## 使用

```bash
# 查询当前天气
weather now Beijing
weather now "New York" --units imperial
weather now Tokyo --units standard

# 查询天气预报
weather forecast Shanghai
weather forecast London --days 5

# 查看帮助
weather --help
weather now --help
```

### 示例输出

```
╭───────────────────────────────╮
│   🌧️  Osaka, JP               │
│   小雨                        │
│   🌡️  11.95°C（体感 11.21°C） │
│   💧 湿度：77%                │
│   💨 风速：1.54 m/s           │
│                               │
╰───────────────────────────────╯
```

## 项目结构

```
weather_cli/
  __init__.py     # 版本信息
  main.py         # CLI 入口 (Click commands)
  api.py          # OpenWeatherMap API 客户端
  config.py       # 配置管理 (.env 加载)
  display.py      # Rich 格式化输出
tests/
  test_api.py     # API 客户端测试
  test_config.py  # 配置加载测试
```

## 开发

```bash
# 运行测试
pytest

# 代码检查
ruff check .
ruff format .
mypy weather_cli/
```

### 开发规范

- 类型注解：所有函数必须有完整类型注解（mypy strict 模式）
- 测试：使用 `responses` 库 mock HTTP 请求，不调用真实 API
- 格式化：ruff，行宽 88
- 文档：Google 风格 docstring
- 环境变量：API key 通过 `.env` 文件管理，绝不硬编码
- 错误处理：API 错误使用自定义 `APIError` 异常，CLI 层捕获并友好提示

## License

MIT
