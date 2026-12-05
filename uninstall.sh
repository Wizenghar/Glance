#!/usr/bin/env bash
# Glance'i kaldırır. Proje klasörüne dokunmaz.
# Ayarları ve metni de silmek için: ./uninstall.sh --hepsi
set -uo pipefail

"$HOME/.local/bin/glance" kapat >/dev/null 2>&1 || true
rm -f "$HOME/.local/bin/glance" "$HOME/.local/share/applications/glance.desktop" \
      "$HOME/.local/share/icons/hicolor/scalable/apps/glance.svg" \
      "$HOME/.local/share/icons/hicolor/scalable/apps/glance-symbolic.svg" \
      "$HOME/.local/share/metainfo/io.github.wizenghar.Glance.metainfo.xml"
update-desktop-database "$HOME/.local/share/applications" >/dev/null 2>&1 || true
kbuildsycoca6 >/dev/null 2>&1 || true

if [[ "${1:-}" == "--hepsi" ]]; then
    rm -f "$HOME/.config/glance.json" "$HOME/.cache/glance.txt" \
          "$HOME/.cache/glance.pid" "$HOME/.cache/glance.pid.lock"
    echo "Glance, ayarları ve metniyle birlikte kaldırıldı."
else
    echo "Glance kaldırıldı. Ayarlar duruyor: ~/.config/glance.json"
fi
