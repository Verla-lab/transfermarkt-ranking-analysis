![Transfermarkt · East 70%, West 30%](../../assets/overview.svg)

<h1 align="center">Como calcular a participação dos clubes no ranking do Transfermarkt com empates e Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Se dois jogadores empatam em segundo, as duas primeiras posições incluem três atletas. Cortar por linha muda a participação de cada clube.

> **Dados fictícios · uso local, sem chave ou serviço pago**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme) é apenas uma referência. A ferramenta lê JSON local, sem acessar o site ou serviços externos.

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
2 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## Como ler o resultado

| club_id | players | value_eur | share_pct | top | included |
| --- | --- | --- | --- | --- | --- |
| East | 2 | 210000000 | 70.00 | 2 | 3 |
| West | 1 | 90000000 | 30.00 | 2 | 3 |

Os valores são 120, 90 e 90 milhões de euros. East soma 210 de 300 milhões, ou 70%. Com apenas as duas primeiras linhas, seriam 57,14%.

## Formato de entrada

Use um ranking autorizado da mesma data desde a primeira posição. Inclua todos os empatados no limite. Use códigos locais e descarte perfis individuais.

Use euros inteiros e posições 1, 2, 2, 4. Repetições idênticas contam uma vez. Conflitos interrompem o cálculo.

| JSON | Formato de entrada |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](../../examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `top` | 1 … N · `rank ≤ top` |
| `category` | `market-values` ✓ · `player` × |
| `sku`, `club_id` | `P1`, `East` |
| `rank`, `price`, `currency` | `1`, `120000000`, `EUR` |

Use o formato do exemplo e uma nova pasta de saída.

```sh
python3 src/export.py --input examples/input.json --out exports/check
```

## FAQ

O denominador é a amostra selecionada, não o elenco inteiro. Confira a próxima página para não perder um empate no fim do arquivo.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Formato de entrada → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

Não guarde nomes nem contatos. Exclua as cópias após a revisão.

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

Informe o corte e a quantidade real de jogadores. Use apenas campos autorizados. Pare se houver verificação, login, recusa ou limite e consulte o responsável. Não envie dados para [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
