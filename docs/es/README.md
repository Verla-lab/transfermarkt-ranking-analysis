![Transfermarkt · East 70%, West 30%](../../assets/overview.svg)

<h1 align="center">Cómo calcular la cuota de valor por club en Transfermarkt con empates y Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Si dos jugadores empatan en el segundo puesto, los dos primeros puestos incluyen a tres jugadores. Cortar por fila cambia el reparto.

> **Datos ficticios · sin conexión, claves ni servicios de pago**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme) solo se menciona como referencia. La herramienta lee JSON local sin acceder al sitio ni a servicios externos.

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
2 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## Interpretación

| club_id | players | value_eur | share_pct | top | included |
| --- | --- | --- | --- | --- | --- |
| East | 2 | 210000000 | 70.00 | 2 | 3 |
| West | 1 | 90000000 | 30.00 | 2 | 3 |

Los tres valores son 120, 90 y 90 millones de euros. East suma 210 de 300 millones: el 70 %. Con las dos primeras filas obtendrías el 57,14 %.

## Formato de entrada

Usa una clasificación autorizada desde el primer puesto, de una misma fecha. Incluye todos los empates del corte. Asigna códigos locales y excluye las fichas individuales.

Usa euros enteros y puestos 1, 2, 2, 4. Los duplicados idénticos cuentan una vez; los conflictos detienen el cálculo.

| JSON | Formato de entrada |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](../../examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `top` | 1 … N · `rank ≤ top` |
| `category` | `market-values` ✓ · `player` × |
| `sku`, `club_id` | `P1`, `East` |
| `rank`, `price`, `currency` | `1`, `120000000`, `EUR` |

Usa el formato del ejemplo y una carpeta de salida nueva.

```sh
python3 src/export.py --input examples/input.json --out exports/check
```

## FAQ

El denominador es la selección, no la plantilla completa. Comprueba la página siguiente: el archivo no permite detectar empates omitidos al final.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Formato de entrada → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

No guardes nombres ni contactos. Elimina las copias después de revisarlas.

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

Indica el corte y el número real de jugadores. Usa solo campos autorizados. Ante verificación, inicio de sesión, rechazo o límite, detente y consulta al responsable. No envíes datos a [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
