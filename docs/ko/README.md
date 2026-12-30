![Transfermarkt · East 70%, West 30%](../../assets/overview.svg)

<h1 align="center">Python으로 Transfermarkt 공동 순위를 반영한 구단별 시장가치 비중 계산하기</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

공동 2위가 두 명이면 상위 2위까지는 세 명입니다. 처음 두 행만 고르면 구단별 비중이 달라집니다.

> **가상 데이터 · 오프라인 · 키와 유료 서비스 불필요**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme)는 참고용입니다. 로컬 JSON만 읽고 사이트나 외부 서비스에 연결하지 않습니다.

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
2 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## 결과 해석

| club_id | players | value_eur | share_pct | top | included |
| --- | --- | --- | --- | --- | --- |
| East | 2 | 210000000 | 70.00 | 2 | 3 |
| West | 1 | 90000000 | 30.00 | 2 | 3 |

세 명의 가치는 각각 1억 2천만, 9천만, 9천만 유로입니다. East는 3억 중 2억 1천만으로 70%입니다. 앞 두 행만 쓰면 57.14%가 됩니다.

## 입력 형식

허가된 동일 시점의 순위표를 1위부터 준비하고 기준 순위의 동점자를 모두 포함합니다. 선수와 구단은 내부 코드로 표시하고 개인 상세 기록은 제외합니다.

유로 정수와 1, 2, 2, 4 순위를 사용합니다. 중복은 한 번만 세고 값이 충돌하면 중단합니다.

| JSON | 입력 형식 |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](../../examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `top` | 1 … N · `rank ≤ top` |
| `category` | `market-values` ✓ · `player` × |
| `sku`, `club_id` | `P1`, `East` |
| `rank`, `price`, `currency` | `1`, `120000000`, `EUR` |

예시 형식을 따르고 매번 새 출력 폴더를 사용하세요.

```sh
python3 src/export.py --input examples/input.json --out exports/check
```

## FAQ

분모는 순위에 든 표본의 합이며 구단 전체가 아닙니다. 마지막 동점자의 누락은 자동으로 알 수 없으므로 다음 페이지를 확인하세요.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[입력 형식 → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

이름과 연락처를 저장하지 말고 검토 후 작업 사본을 삭제하세요.

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

기준 순위와 실제 인원수를 같이 표시하세요. 허가된 최소 항목만 사용하세요. 인증, 로그인, 거부, 제한이 발생하면 중단하고 담당자에게 문의하세요. 다음 서비스에 데이터를 보내지 마세요: [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=transfermarkt-ranking-analysis&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
