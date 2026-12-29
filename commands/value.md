---
description: |
  深度估值分析 (Valuation Engine)
  /value dcf <ticker> - 三情景 DCF (Bull/Base/Bear)
  /value reverse <ticker> - 反向 DCF (现价隐含什么增长预期)
  /value epv <ticker> - EPV 盈利能力价值 (Greenwald 三要素)
  /value eva <ticker> - EVA 经济增加值 (ROIC vs WACC)
  /value mc <ticker> - 蒙特卡洛模拟 (概率加权公允价值)
  /value all <ticker> - 运行所有估值方法
---

If this step came from a research plan, follow its assigned skill directly. Reuse previous evidence, skip the menu and let the parent combine the output.

# /value - Valuation Engine

深度估值分析工具。基于 rollingSirius/equity-research-skill (MIT License) 重写，零外部依赖。

## Step 1: 识别子命令

| 子命令 | 功能 | 适用场景 |
|--------|------|---------|
| `dcf` | 三情景 DCF | 常规估值，有明确增长预期 |
| `reverse` | 反向 DCF | 检查市场定价是否过度乐观/悲观 |
| `epv` | EPV/三要素 | 判断是否有护城河，保守估值 |
| `eva` | EVA 经济增加值 | 分析 ROIC vs WACC，是否创造价值 |
| `mc` | 蒙特卡洛 | 不确定性高，需要概率分布 |
| `all` | 全部方法 | 综合估值，生成完整报告 |

## Step 2: 获取输入数据

按 `skills/_shared/data-access.md` 检测模式并取数：
- **MCP 模式**：`get_ticker_info(ticker)` + `get_price_history(ticker, period='1y')`
- **Hosted 模式**：用宿主行情/财报插件取同一组字段（checklist 见 data-access.md），注明来源与报告期

配置中填写 `industry`。银行、保险公司使用 `bank`、`insurance`，采用股权口径盈利能力模型，避免套用企业自由现金流模型。负现金流可出现在预测前期，永续期要求可持续的正现金流。无法满足时应说明局限，不能把负值替换成假设的正值。

## Step 3: 构建假设 (Assumptions)

根据 `skills/dive/` 中相关 lens 的分析结果（建议先跑 `business-model` + `forensic-check`），构建：

```json
{
  "price": <当前股价>,
  "shares": <总股本 (百万)>,
  "net_debt": <净债务 (百万)>,
  "wacc": <加权平均资本成本，通常 8-12%>,
  "terminal_g": <永续增长率，通常 2-3%>,
  "scenarios": [
    {
      "name": "base",
      "prob": 0.5,
      "revenue": [<未来5年营收预测>],
      "fcf_margin": [<对应 FCF 利润率>],
      "fade_years": 5,
      "fade_g_start": 0.10,
      "annual_dilution": 0.01
    },
    {
      "name": "bull",
      "prob": 0.25,
      "revenue": [...],
      "fcf_margin": [...],
      "fade_years": 5,
      "fade_g_start": 0.15
    },
    {
      "name": "bear",
      "prob": 0.25,
      "revenue": [...],
      "fcf_margin": [...],
      "fade_years": 3,
      "fade_g_start": 0.05
    }
  ]
}
```

## Step 4: 运行估值

```bash
python3 scripts/valuation.py --config assumptions.json
```

## Step 5 个人投资者解读

先解释目前价格隐含的假设、下行情景和下次复核条件，再给数据来源。遵守 `skills/_shared/output-standards.md`。

## 常见错误避免

1. **WACC < g**: 必须确保 WACC > terminal growth rate
2. **Probability ≠ 100%**: Bull + Base + Bear 概率之和必须为 100%
3. **TV > 80%**: 如果终值占比超过 80%，说明过度依赖远期假设
4. **Negative FCF**: 如果公司 FCF 为负，DCF 不适用，改用 EV/Sales 或 P/S



## 相关 Skills

- 估值基础：本文件 Glossary 表
- `skills/dive/financial-forensics.md` - 财报质量检查
- `skills/engines/forensic-check.md` - 估值前置排雷（建议先跑）
- `scripts/valuation.py` - 估值引擎脚本

For sustainable bank or insurance dividends, consider the explicit ddm model. Use valuation_backtest only with dated, sourced assumptions and comparable outcomes. Report forecast horizon and error alongside a baseline where available. See [model checks](../docs/history.md).
