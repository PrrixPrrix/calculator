set -euo pipefail
cd -- "$(dirname -- "$0")/.."

IMAGE="${1:-calculator:ci}"
OUT="$(mktemp -d)"

echo "=== Container smoke test: $IMAGE ==="
podman run --rm \
  -v "$PWD/smoke:/app/smoke:ro" \
  -v "$OUT:/app/out" \
  "$IMAGE" smoke/input.csv out/result.csv

diff --strip-trailing-cr smoke/expected.csv "$OUT/result.csv"
echo "Smoke test passed"
