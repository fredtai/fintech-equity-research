---
name: fintech-equity-research
description: Plan US, Hong Kong and mainland China stock research, interpret financial statements, compare peers and explain valuation assumptions. Live verification requires configured local data tools. 股票研究、财报核验、八维同行比较和估值解读。
compatibility: Offline analysis by default. Live data requires network access and explicit local MCP server startup with --online.
allowed-tools: Read mcp__fintech-equity-data__get_ticker_info mcp__fintech-equity-data__get_price_history mcp__fintech-equity-data__get_sec_filings mcp__fintech-equity-data__get_hkex_disclosures mcp__fintech-equity-data__get_macro_data mcp__fintech-equity-data__get_news_signals mcp__fintech-equity-data__fiscal_calendar mcp__fintech-equity-data__batch_ticker_info mcp__fintech-equity-data__get_ah_spread mcp__fintech-equity-data__get_service_metrics mcp__fintech-equity-data__cross_check_financials mcp__fintech-equity-data__get_annual_financials mcp__fintech-equity-data__statement_versions mcp__fintech-equity-data__run_research mcp__fintech-equity-data__compare_valuations mcp__fintech-equity-data__valuation_backtest mcp__fintech-equity-data__plan_research mcp__fintech-equity-data__resolve_industry mcp__fintech-equity-data__peer_universe mcp__fintech-equity-data__benchmark_history mcp__fintech-equity-data__industry_benchmark mcp__fintech-equity-data__industry_valuation
license: Apache-2.0
# Data and dependency provenance for fiscal_calendar.json, us_tickers.json and securities.csv is recorded in LICENSES.md.
version: 3.8.0
displayName: Fintech Equity Research
author: fredtai
tags:
  - equity-research
  - valuation
  - forensic-accounting
  - financial-analysis
  - us-hk-cn-markets

metadata:
  data-classification: public
  network-egress:
    - "https://www.apple.com"
    - "https://www.microsoft.com"
    - "https://datacenter-web.eastmoney.com"
    - "https://query1.finance.yahoo.com"
    - "https://query2.finance.yahoo.com"
    - "https://data.sec.gov"
    - "https://www.sec.gov"
    - "https://feeds.bbci.co.uk"
    - "https://www.reutersagency.com"
    - "https://www.ft.com"
    - "https://feeds.bloomberg.com"
    - "https://www1.hkexnews.hk"
    - "https://api.stlouisfed.org"
    - "https://fred.stlouisfed.org"
    - "https://feeds.finance.yahoo.com"
    - "https://newsapi.org"
  scopes:
    - read:market-data
    - read:financial-statements
    - read:filings
    - read:macro-data
    - write:local-cache
  env-required: optional
  env-vars:
    - FRED_API_KEY
    - NEWS_API_KEY
  third-party-licenses:
    - package: anthropic-equity-research-skills
      license: Apache-2.0
      source: github.com/anthropics/financial-services
      attribution: vendored with LICENSE and NOTICE preserved in-tree
    - package: equity-research-skill valuation engine
      license: MIT
      source: github.com/rollingSirius/equity-research-skill
      attribution: rewritten in scripts/valuation.py; credit in source header
---

# Fintech Equity Research Toolkit

**Permission boundary** — Work from user-supplied material by default. Only invoke data tools explicitly enabled for the session. For local live data, the operator must add `--online` to the MCP startup arguments. Never install software or enable providers automatically.

A free, self-hosted equity research agent for US · HK · CN markets. Works in two modes: **MCP mode** (local agents — a local `fintech-equity-data` server supplies data) and **hosted mode** (cloud agents — the host's own market-data plugin supplies the same fields; methodology is unchanged, see `skills/_shared/data-access.md`). Core valuation/forensic engines are pure Python stdlib — zero dependencies.

---

## Research planning · 多意图任务编排

In MCP mode call `plan_research(query, context)` once for a compound question. Supply only the previous result's context when relevant. The planner returns tasks, never completed research. Check the original question for missing intents, ticker ambiguity, exclusions and requested order. Ask one focused question if a missing detail blocks the result. For unfamiliar names, verify the issuer and listing before fetching data.

Hosted agents can apply the generated table below. Identify ALL requested goals. Use the longest specific phrase, keep negated steps out, and resolve references from the conversation. Preserve each ticker, fiscal period, industry, metric and valuation method. Include implicit prerequisites for data retrieval, even when the user only asks for a final value.

<!-- routes -->
| Intent | Examples | Command | Skill | After, if requested |
|---|---|---|---|---|
| screen | 选股 · 篩選 · screen · screener | `/probe` | `skills/probe/themes.md` | — |
| supply | 供应链 · 产业链 · supply chain · suppliers | `/probe` | `skills/probe/supply-chain.md` | screen |
| alternatives | 替代标的 · 替代方案 · alternative plays | `/probe` | `skills/probe/alt-plays.md` | screen, supply |
| macro | 宏观 · 宏觀 · yield curve · interest rates | `/landscape` | `skills/landscape/yield-curve.md` | — |
| labor | 就业 · 非农 · payrolls · unemployment | `/landscape` | `skills/landscape/labor-market.md` | — |
| trade | 进出口 · 出口 · trade flows · tariffs | `/landscape` | `skills/landscape/trade-flows.md` | — |
| business | 深度分析 · 分析 · business model · moat | `/dive` | `skills/dive/business-model.md` | screen |
| preview | 财报前瞻 · 业绩预告 · earnings preview · pre-earnings | `/dive` | `anthropic-equity-research-skills/earnings-preview/GUIDE.md` | business |
| earnings | 财报 · 財報 · earnings · results | `/dive` | `skills/dive/earnings-scorecard.md` | business |
| verify | 核对 · 核验 · restatement · reconcile | `/dive` | `skills/dive/reporting-quality.md` | earnings |
| cash | 现金流 · 現金流 · cash flow · accruals | `/dive` | `skills/dive/financial-forensics.md` | earnings, verify |
| management | 管理层 · 高管 · governance · management | `/dive` | `skills/dive/management.md` | business |
| forensics | 排雷 · 财务造假 · Beneish · Altman | `/dive` | `skills/engines/forensic-check.md` | earnings, verify, cash |
| peers | 同行 · 同业 · benchmark · peers | `/dive` | `skills/dive/peers.md` | business, earnings, verify, cash, forensics |
| value | 估值 · 合理价格 · valuation · fair value | `/value` | `commands/value.md` | screen, supply, alternatives, macro, labor, trade, business, preview, earnings, verify, cash, management, forensics, peers, events |
| events | 事件 · 新闻 · catalyst · news | `/track` | `skills/track/event-radar.md` | earnings, verify |
| thesis | 证伪 · 逻辑变化 · thesis · invalidation | `/track` | `skills/track/thesis-check.md` | events, value |
| watch | 跟踪 · 追踪 · watchlist · monitor | `/track` | `skills/track/watchlist.md` | screen, supply, alternatives, macro, labor, trade, business, preview, earnings, verify, cash, management, forensics, peers, value, events, thesis |
<!-- /routes -->

**Routing rules:**

1. Run selected tasks only. A dependency in the last column orders two selected tasks. Run independent tasks in the user's order or in parallel. A direct instruction overrides an inferred match. Distinguish earnings preview from released results. Hosted preview uses guidance and explicit scenarios.
2. Apply `skills/_shared/data-access.md` once. Share observations by issuer, period, basis and source. Review discrepancies before dependent work. If a required input is missing, mark that step blocked, continue independent tasks and state the gap.
3. For peer requests, resolve the segment and source taxonomy first. Compute only compatible KPIs. Pass suitable multiples or explicitly stated assumptions to `industry_valuation`. For DCF, EPV, EVA or simulations use `commands/value.md` and `scripts/valuation.py`. Financial institutions need equity models. Cross-market filing lookup for mainland listings requires an issuer report or a host data tool.
4. Execute each listed skill once, skip its entry menu, merge the findings and apply `skills/_shared/output-standards.md` once. The final report should show the tasks performed and unresolved questions. Never fabricate a score for blocked work.

## ⛔ Non-Negotiable Rules (MANDATORY on every analysis)

1. **Latest data first.** Always use the most recently published reporting period available from the data source — never rely on memory or training data for financials, prices, or filings. State the exact period used in the Data & Sources header.
2. Lead with a plain-language takeaway, supporting facts, downside and next disclosure to monitor. Follow `skills/_shared/output-standards.md`. Signal Block and JSON are opt-in only.
3. Business and earnings reviews use `docs/octagon.md` with the target, eligible industry median and two same-industry leaders. Never invent ratings or close gaps in missing evidence.
4. Cite dates, units and sources beside facts. Give a testable reason to revisit the conclusion.

## 🛠️ Command Families (5)

| Command | Trigger | Depth | Flow |
|---|---|---|---|
| `/probe` | thematic discovery 主题/选股 | breadth-first | themes → supply-chain → alt-plays |
| `/dive` | single-stock 单票深挖 | 2-4h depth | menu: business-model · financial-forensics · earnings-scorecard · reporting-quality · management · forensic-check(engine) · [local-only lenses] |
| `/value` | valuation 估值 | 30-45min | args: dcf · reverse · epv · eva · monte-carlo · all → `scripts/valuation.py` |
| `/track` | monitoring 跟踪 | rolling | watchlist · thesis-check · event-radar |
| `/landscape` | macro 宏观 | monthly | yield-curve → trade-flows → labor-market |

Run sub-lenses in parallel where independent; state evidence hierarchy (P0 issuer filings > P1 provider data > P2 sentiment).

## ⚙️ Engines (pure stdlib, `scripts/`)

- **Valuation**: 3-scenario DCF, Reverse DCF (implied expectations), EPV, EVA (ROIC vs WACC), Monte Carlo, PVGO, Kelly-lite sizing.
- **Forensic**: Beneish M-Score, Altman Z-Score, cash-flow quality → grade A/B/C/D.

## 📚 Project Structure

```
SKILL.md            ← routing authority + rules (this file)
commands/           ← 5 command dispatchers (route → menu → skill)
config/             ← intents.json · industries.json · mode.md (Analyst/PM/Skeptic) · style.md (CN/EN output)
skills/             ← research lenses + _shared standards + engines/
scripts/            ← valuation.py · forensic.py (stdlib only)
mcp-server/         ← local data server (MCP mode only)
prompts/            ← hosted-mode no-data prompt templates
anthropic-equity-research-skills/  ← vendored library [local-only]
docs/               ← architecture.md · data-sources.md · tools.md
```

## Setup

- **Local agents (MCP mode)**: `pip install -r requirements.txt`, then register the server from `.mcp.json` (or `uv run mcp-server/server.py`). Optional keys via env only: `FRED_API_KEY`, `NEWS_API_KEY`.
- **Hosted agents**: Use supplied evidence by default. Hosted data plugins require independent authorization. For Copilot upload only the standalone release SKILL.md or copilot-skill.zip.

## Personalization

- `config/mode.md` — role presets (Analyst default / PM / Skeptic).
- `config/style.md` — default 中文 output with English terms; switch to full EN on request.

## License

Apache-2.0. Vendored Anthropic skills Apache-2.0 (see `anthropic-equity-research-skills/LICENSE`); valuation engine adapted from rollingSirius/equity-research-skill (MIT).
