#!/usr/bin/env bash
set -euo pipefail
python -c 'import eximbank_exchange as x; print(hasattr(x, "fetch_rates"))'
python - <<'PY'
from eximbank_exchange.core import build_url
print(build_url("TESTKEY", date="2024-01-02", table="AP01"))
PY
