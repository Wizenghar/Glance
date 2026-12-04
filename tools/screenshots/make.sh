#!/usr/bin/env bash
# docs/screenshots/ altındaki ekran görüntülerini (TR + EN) yeniden oluşturur.
# Ekranın görüntüsü alınmaz; pencereler geçici bir HOME ile görünmeden çizilir.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
OUT="$ROOT/docs/screenshots"
mkdir -p "$OUT"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

for lang in en tr; do
    mkdir -p "$TMP/$lang"
    HOME="$TMP/$lang" python3 "$HERE/settings_shots.py" "$ROOT/glance" "$OUT" "$lang"
    HOME="$TMP/$lang" python3 "$HERE/overlay_shot.py" "$ROOT/glance" "$OUT/overlay-$lang.png" "$lang"
    echo "$OUT/overlay-$lang.png"
done
