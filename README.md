# korea-eximbank-exchange-cli

Korea Eximbank (한국수출입은행) OpenAPI 기반 환율 조회 CLI이다. 지정한 날짜의 KRW 기준 환율표(AP01/일반고시환율 등)를 JSON/CSV로 출력한다.

- 공식 API: https://www.koreaexim.go.kr/site/program/financial/exchangeJSON
- 인증키: 환경변수 `KOREAEXIM_API_KEY` 사용

## Quickstart

```bash
pip install -e .
export KOREAEXIM_API_KEY="<발급키>"
eximbank-exchange --date 2024-12-31 --table AP01 --format json | jq '.'
```

## 사용법

```bash
eximbank-exchange -h
```

옵션:
- `--date YYYY-MM-DD` 또는 `YYYYMMDD` (기본: 오늘, KST)
- `--table AP01|AP02|AP12` (기본: AP01)
- `--format json|csv` (기본: json)
- `--filter <CURRENCY>` 특정 통화만 필터 (예: USD, JPY)

## 예시

```bash
eximbank-exchange --date 2025-01-02 --table AP01 --filter USD --format json
```

## 출력 필드(요약)
Korea Eximbank는 통화별 매매기준율, 현찰/송금 매매율 등을 제공한다. API 스펙상 필드명은 `cur_unit`, `ttb`, `tts`, `deal_bas_r` 등이 포함된다. 상세는 공식 문서를 참조하라.

## 환경변수
- `KOREAEXIM_API_KEY`: 필수. 공공데이터포털/은행 사이트에서 발급.

## 참고
- 문서: https://www.koreaexim.go.kr/
- 데이터 정책/제한: 일 단위 요청 제한이 있을 수 있음. 에러 메시지를 확인하라.

## 라이선스
MIT
