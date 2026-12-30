![Transfermarkt · East 70%, West 30%](../../assets/overview.svg)

<h1 align="center">用 Python 分析 Transfermarkt 身价榜：并列名次怎么算俱乐部占比？</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

想知道哪家俱乐部占据身价榜前两名的大头，直接取前两行会算错。第二名如果有两人并列，就应该用三个人的身价做分母。

> **虚构数据 · 本地分析 · 不需要密钥或付费服务**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme) 仅作背景说明。工具只读本地 JSON，不请求网站，也不调用验证码服务。

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
2 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## 如何读结果

| club_id | players | value_eur | share_pct | top | included |
| --- | --- | --- | --- | --- | --- |
| East | 2 | 210000000 | 70.00 | 2 | 3 |
| West | 1 | 90000000 | 30.00 | 2 | 3 |

前三人的身价是 1.2 亿、9000 万、9000 万欧元。East 拥有第一名和一位并列第二，合计 2.1 亿，占 3 亿的 70%。若按文件顺序只取两行，East 的占比就被低估为 57.14%。

## 输入约定

从获准使用的同一期榜单第 1 名开始，保留截止名次的所有并列记录。用本地代号代替球员和俱乐部标识，金额统一为整数欧元。详情页重复出现的球员不再计入。

输入整数欧元，不能用“百万欧元”作单位。排名按 1、2、2、4 填。相同记录只计一次，同一代号数值冲突则停止。

| JSON | 输入约定 |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](../../examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `top` | 1 … N · `rank ≤ top` |
| `category` | `market-values` ✓ · `player` × |
| `sku`, `club_id` | `P1`, `East` |
| `rank`, `price`, `currency` | `1`, `120000000`, `EUR` |

按示例结构准备文件，每次指定新的输出目录。

```sh
python3 src/export.py --input examples/input.json --out exports/check
```

## FAQ

这个比例只针对入榜样本，不代表全队或联赛身价。文件末尾漏掉的并列者无法自动推断；要先核对下一页，再确认样本完整。

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[输入约定 → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

不保留姓名、联系方式或个人档案，核对后删除工作副本。

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

交付报告时，把截止名次和实际入选人数一起列出。 只用有权处理的最少字段。若上游出现验证、登录、拒绝或限流，立即停止并联系数据负责人。不要将数据发送至 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme)。

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
