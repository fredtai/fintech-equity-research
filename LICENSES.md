# 数据与依赖许可登记

项目原创代码、说明和整理工作按 [Apache-2.0](LICENSE) 发布。第三方权利归各自持有人。上游研究指南保留 [原许可](anthropic-equity-research-skills/LICENSE) 和 [声明](NOTICE.md)。改名为 GUIDE.md 仅用于区分主入口。

| 文件 | 来源和核验边界 |
| --- | --- |
| docs/fiscal_calendar.json | 仓库 4e5cc1f 引入的财年参考事实。历史记录未附逐条授权或原始出处。使用前核对发行人年报及财年变更。 |
| mcp-server/us_tickers.json | e318fcc 从旧样例整理的代码与 CIK 对照。以 [SEC 名录](https://www.sec.gov/files/company_tickers.json) 复核，不保证更新。 |
| config/securities.csv | 项目维护的发行人、上市地和行业对照。用行内来源及各交易所、公司披露复核。SIC、HSICS、申万、GICS 等标准的名称及分类权利仍属各权利人。 |

上述历史资料缺少完整来源链的部分需在再分发前补证。项目许可不授予第三方数据库或商标权。SQLite 核心为 [公共领域](https://sqlite.org/copyright.html)，使用 SQL 本身不能判定 GPL 或 AGPL 义务。

## 外部数据

Yahoo Finance 数据受其条款约束，yfinance 提示个人研究用途。SEC、HKEX、FRED 及其原始数据商、NewsAPI、Yahoo、BBC、Reuters、FT、Bloomberg 订阅、Apple 与 Microsoft 投资者资料、东方财富均按各自访问和再分发条款使用。公开访问或开源客户端不代表取得商用、缓存或转售权。商用前核实地域、账户、速率及授权。详见 [出站清单](SECURITY.md)。

## v3.8 开发环境依赖快照

以下为本次 Python 环境发行包元数据，含测试依赖。安装版本可能变化。源码包未打包这些第三方库。分发二进制时还需核查所含原生库、许可证文本和通知义务。

| Distribution | Version | Declared license |
| --- | --- | --- |
| [annotated-types](https://pypi.org/project/annotated-types/0.8.0/) | 0.8.0 | MIT |
| [anyio](https://pypi.org/project/anyio/4.16.0/) | 4.16.0 | MIT |
| [attrs](https://pypi.org/project/attrs/26.1.0/) | 26.1.0 | MIT |
| [beautifulsoup4](https://pypi.org/project/beautifulsoup4/4.15.0/) | 4.15.0 | MIT License |
| [certifi](https://pypi.org/project/certifi/2026.11.20/) | 2026.11.20 | MPL-2.0 |
| [cffi](https://pypi.org/project/cffi/2.1.1/) | 2.1.1 | MIT-0 |
| [charset-normalizer](https://pypi.org/project/charset-normalizer/3.5.3/) | 3.5.3 | MIT |
| [click](https://pypi.org/project/click/8.5.1/) | 8.5.1 | BSD-3-Clause |
| [coverage](https://pypi.org/project/coverage/7.18.0/) | 7.18.0 | Apache-2.0 |
| [cryptography](https://pypi.org/project/cryptography/51.0.1/) | 51.0.1 | Apache-2.0 OR BSD-3-Clause |
| [curl_cffi](https://pypi.org/project/curl_cffi/0.17.1/) | 0.17.1 | MIT |
| [feedparser](https://pypi.org/project/feedparser/6.0.14/) | 6.0.14 | BSD-2-Clause |
| [feedparser-sgmllib](https://pypi.org/project/feedparser-sgmllib/2.2.0/) | 2.2.0 | PSF-2.0 |
| [h11](https://pypi.org/project/h11/0.16.0/) | 0.16.0 | MIT |
| [httpcore](https://pypi.org/project/httpcore/1.0.9/) | 1.0.9 | BSD-3-Clause |
| [httpcore2](https://pypi.org/project/httpcore2/2.18.2/) | 2.18.2 | BSD-3-Clause |
| [httpx](https://pypi.org/project/httpx/0.29.0/) | 0.29.0 | BSD-3-Clause |
| [httpx-sse](https://pypi.org/project/httpx-sse/0.4.3/) | 0.4.3 | MIT |
| [httpx2](https://pypi.org/project/httpx2/2.18.2/) | 2.18.2 | BSD-3-Clause |
| [idna](https://pypi.org/project/idna/3.22/) | 3.22 | BSD-3-Clause |
| [jsonschema](https://pypi.org/project/jsonschema/4.26.0/) | 4.26.0 | MIT |
| [jsonschema-specifications](https://pypi.org/project/jsonschema-specifications/2025.9.1/) | 2025.9.1 | MIT |
| [lxml](https://pypi.org/project/lxml/6.2.1/) | 6.2.1 | BSD-3-Clause |
| [mcp](https://pypi.org/project/mcp/1.30.0/) | 1.30.0 | MIT |
| [mcp-types](https://pypi.org/project/mcp-types/2.4.1/) | 2.4.1 | MIT |
| [numpy](https://pypi.org/project/numpy/2.5.5/) | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 |
| [opentelemetry-api](https://pypi.org/project/opentelemetry-api/1.46.2/) | 1.46.2 | Apache-2.0 |
| [pandas](https://pypi.org/project/pandas/3.1.2/) | 3.1.2 | BSD-3-Clause |
| [peewee](https://pypi.org/project/peewee/4.5.4/) | 4.5.4 | MIT (bundled LICENSE) |
| [pip](https://pypi.org/project/pip/26.3.1/) | 26.3.1 | MIT |
| [platformdirs](https://pypi.org/project/platformdirs/4.16.0/) | 4.16.0 | MIT |
| [protobuf](https://pypi.org/project/protobuf/7.37.1/) | 7.37.1 | BSD-3-Clause |
| [pycparser](https://pypi.org/project/pycparser/3.12/) | 3.12 | BSD-3-Clause |
| [pydantic](https://pypi.org/project/pydantic/2.14.4/) | 2.14.4 | MIT |
| [pydantic-settings](https://pypi.org/project/pydantic-settings/2.16.4/) | 2.16.4 | MIT |
| [pydantic_core](https://pypi.org/project/pydantic_core/2.50.5/) | 2.50.5 | MIT |
| [PyJWT](https://pypi.org/project/PyJWT/2.15.1/) | 2.15.1 | MIT |
| [pypdf](https://pypi.org/project/pypdf/7.4.2/) | 7.4.2 | BSD-3-Clause |
| [python-dateutil](https://pypi.org/project/python-dateutil/4.0.0/) | 4.0.0 | BSD-3-Clause |
| [python-dotenv](https://pypi.org/project/python-dotenv/1.2.4/) | 1.2.4 | BSD-3-Clause |
| [python-multipart](https://pypi.org/project/python-multipart/0.0.37/) | 0.0.37 | Apache-2.0 |
| [pytz](https://pypi.org/project/pytz/2026.6/) | 2026.6 | MIT |
| [PyYAML](https://pypi.org/project/PyYAML/6.0.5/) | 6.0.5 | MIT |
| [referencing](https://pypi.org/project/referencing/0.37.0/) | 0.37.0 | MIT |
| [requests](https://pypi.org/project/requests/2.34.2/) | 2.34.2 | Apache-2.0 |
| [rpds-py](https://pypi.org/project/rpds-py/2026.9.1/) | 2026.9.1 | MIT |
| [ruff](https://pypi.org/project/ruff/0.17.8/) | 0.17.8 | MIT |
| [soupsieve](https://pypi.org/project/soupsieve/4.1.6/) | 4.1.6 | MIT |
| [sse-starlette](https://pypi.org/project/sse-starlette/4.0.1/) | 4.0.1 | BSD-3-Clause |
| [starlette](https://pypi.org/project/starlette/1.11.2/) | 1.11.2 | BSD-3-Clause |
| [truststore](https://pypi.org/project/truststore/0.10.5/) | 0.10.5 | MIT |
| [typing-inspection](https://pypi.org/project/typing-inspection/0.4.5/) | 0.4.5 | MIT |
| [typing_extensions](https://pypi.org/project/typing_extensions/4.16.0/) | 4.16.0 | PSF-2.0 |
| [tzdata](https://pypi.org/project/tzdata/2026.6/) | 2026.6 | Apache-2.0 |
| [urllib3](https://pypi.org/project/urllib3/2.8.1/) | 2.8.1 | MIT |
| [uvicorn](https://pypi.org/project/uvicorn/0.58.0/) | 0.58.0 | BSD-3-Clause |
| [websockets](https://pypi.org/project/websockets/17.4/) | 17.4 | BSD-3-Clause |
| [yfinance](https://pypi.org/project/yfinance/1.9.0/) | 1.9.0 | Apache-2.0 |
