
#!/usr/bin/env bash
set -euo pipefail

echo "===== LINT ====="
ruff check app.py tests/

echo "===== TEST ====="
python -m pytest -v

echo "===== BUILD ====="
docker build -t devops-capstone:test .

echo "===== SECURITY SCAN ====="
trivy image --ignore-unfixed --severity HIGH,CRITICAL --exit-code 1 devops-capstone:test

echo "===== CI PIPELINE PASSED ====="
