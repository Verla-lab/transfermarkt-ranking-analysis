![Transfermarkt · East 70%, West 30%](assets/overview.svg)

# Transfermarkt: compare club market values with tied ranks

[English](README.md) · [简体中文](docs/zh-CN/README.md) · [日本語](docs/ja/README.md) · [Español](docs/es/README.md) · [Português (BR)](docs/pt-BR/README.md) · [한국어](docs/ko/README.md)

## Introduction

Which club accounts for most of the value in the top two ranks? Taking two rows gives a different answer when two players share second place. Keep the tie before calculating club shares.

> **Synthetic data · offline analysis · no key or paid service**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme) is mentioned for context only. This tool reads local JSON; it neither fetches pages nor calls a solver.

## Quick Start

Run from the repository root with Python 3.12. The example uses only the standard library and writes to a new directory. No network access is needed.

```sh
python3 src/export.py --out exports/demo
```

```text
2 rows | report.csv + report.json
```

[Input JSON](examples/input.json) → [CSV](examples/report.csv) · [JSON](examples/report.json)

## Read the result

| club_id | players | value_eur | share_pct | top | included |
| --- | --- | --- | --- | --- | --- |
| East | 2 | 210000000 | 70.00 | 2 | 3 |
| West | 1 | 90000000 | 30.00 | 2 | 3 |

The first three values are €120m, €90m and €90m. East has the first and one joint second: €210m of €300m, or 70%. Cutting after two rows would give East just 57.14% if West came second.

## Input contract

Start at rank 1 on one authorized list, in one currency and at one point in time. Include every entry tied at the cutoff. Keep the ranking row, not the separate player profile. Use a local code per player and club.

Use whole euros, not millions. Use competition ranks (1, 2, 2, 4). Identical repeats count once; conflicting entries stop the run.

| JSON | Input contract |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `top` | 1 … N · `rank ≤ top` |
| `category` | `market-values` ✓ · `player` × |
| `sku`, `club_id` | `P1`, `East` |
| `rank`, `price`, `currency` | `1`, `120000000`, `EUR` |

Copy the sample format. Use a new output directory each time.

```sh
python3 src/export.py --input examples/input.json --out exports/check
```

## FAQ

The denominator is the included ranking sample, not the league or full squads. A missing last tie cannot be detected from a truncated file. Check the next page before certifying completeness.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Input contract → Python](src/analysis.py) · [Tests](tests/test_analysis.py) · [Support](SUPPORT.md)

## Responsible Use

Do not retain names, contacts or personal records. Delete working copies after review.

[Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Review](REVIEW.md)

## Conclusion

Report the cutoff and actual headcount together. Use only authorized, minimized files. Stop on a challenge, sign-in, denied access or rate limit and ask the data owner. Do not send data to [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](LICENSE)
