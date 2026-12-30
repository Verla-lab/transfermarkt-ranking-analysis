![Transfermarkt · East 70%, West 30%](../../assets/overview.svg)

<h1 align="center">Python で Transfermarkt の同順位を含めたクラブ別市場価値の割合を計算</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

上位2位の市場価値を集計するとき、2位が2人なら対象は3人です。先頭2行だけを取ると割合が変わります。

> **架空データ・オフライン・鍵や有料サービスは不要**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme)は参考情報です。ローカル JSON のみを読み、サイトや外部サービスに接続しません。

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
2 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## 結果の読み方

| club_id | players | value_eur | share_pct | top | included |
| --- | --- | --- | --- | --- | --- |
| East | 2 | 210000000 | 70.00 | 2 | 3 |
| West | 1 | 90000000 | 30.00 | 2 | 3 |

1億2000万、9000万、9000万ユーロのうち、East は1位と同率2位の1人を保有。3億中2億1000万で70%です。先頭2行だけなら57.14%になります。

## 入力仕様

利用許可のある同じ時点のランキングを1位から用意し、境界の同順位を全員含めます。選手とクラブには管理番号を使い、個人ページを除きます。

単位は1ユーロ。順位は1、2、2、4。同じ記録は1回のみ集計し、矛盾があれば停止します。

| JSON | 入力仕様 |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](../../examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `top` | 1 … N · `rank ≤ top` |
| `category` | `market-values` ✓ · `player` × |
| `sku`, `club_id` | `P1`, `East` |
| `rank`, `price`, `currency` | `1`, `120000000`, `EUR` |

例に合わせて入力を整え、毎回新しい出力先を指定します。

```sh
python3 src/export.py --input examples/input.json --out exports/check
```

## FAQ

分母は選んだ順位内の合計で、クラブ全体ではありません。末尾の同順位の欠落は検出できないため次ページを確認します。

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[入力仕様 → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

氏名や連絡先を保存せず、確認後に作業用ファイルを削除します。

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

順位と実人数を併記します。 許可された必要最小限の項目のみを使います。認証、拒否、制限時は停止して管理者へ。次のサービスへデータを送信しません： [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme)。

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
