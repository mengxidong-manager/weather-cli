# Weather CLI

天气查询命令行工具，基于 OpenWeatherMap API。

## 技术栈

- Python 3.9+
- Click (CLI 框架)
- Rich (终端美化输出)
- Requests (HTTP 客户端)
- python-dotenv (环境变量管理)

## 项目结构

```
weather_cli/        # 主包
  __init__.py       # 版本信息
  main.py           # CLI 入口 (Click commands)
  api.py            # OpenWeatherMap API 客户端
  config.py         # 配置管理 (.env 加载)
  display.py        # Rich 格式化输出
tests/              # 测试目录
  test_api.py       # API 客户端测试 (使用 responses mock)
  test_config.py    # 配置加载测试
```

## 常用命令

```bash
# 安装依赖（开发模式）
pip install -e ".[dev]"

# 查询当前天气
weather now Beijing
weather now "New York" --units imperial

# 查询天气预报
weather forecast Shanghai --days 3

# 运行测试
pytest

# 代码检查
ruff check .
ruff format .
mypy weather_cli/
```

## 开发规范

- 类型注解：所有函数必须有完整的类型注解，mypy strict 模式
- 测试：使用 `responses` 库 mock HTTP 请求，不要在测试中调用真实 API
- 格式化：使用 ruff，行宽 88
- 文档：函数使用 Google 风格 docstring
- 环境变量：API key 通过 `.env` 文件管理，绝不硬编码
- 错误处理：API 错误使用自定义 `APIError` 异常，CLI 层捕获并友好提示
