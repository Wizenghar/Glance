#!/usr/bin/env bash
# Glance'i kullanıcı için kurar: ~/.local/bin/glance proje dosyasına bağlanır,
# uygulama menüsüne kısayol eklenir. Projede yapılan değişiklikler anında geçerli olur.
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="$HOME/.local/bin"
APP_DIR="$HOME/.local/share/applications"
BIN="$BIN_DIR/glance"

mkdir -p "$BIN_DIR" "$APP_DIR"
chmod +x "$DIR/glance"

# Çalışan bir Glance varsa kapat
"$BIN" kapat >/dev/null 2>&1 || true

ln -sfn "$DIR/glance" "$BIN"
sed "s|@BIN@|$BIN|" "$DIR/glance.desktop" > "$APP_DIR/glance.desktop"

# Logo (uygulama menüsü ve tepsi simgesi)
ICON_DIR="$HOME/.local/share/icons/hicolor/scalable/apps"
mkdir -p "$ICON_DIR"
ln -sfn "$DIR/assets/glance.svg" "$ICON_DIR/glance.svg"
ln -sfn "$DIR/assets/glance-symbolic.svg" "$ICON_DIR/glance-symbolic.svg"
touch "$HOME/.local/share/icons/hicolor"
gtk-update-icon-cache -q -t -f "$HOME/.local/share/icons/hicolor" >/dev/null 2>&1 || true

# AppStream tanımı (uygulama mağazaları / Discover için uygulama bilgisi)
META_DIR="$HOME/.local/share/metainfo"
mkdir -p "$META_DIR"
ln -sfn "$DIR/glance.metainfo.xml" "$META_DIR/io.github.wizenghar.Glance.metainfo.xml"

update-desktop-database "$APP_DIR" >/dev/null 2>&1 || true
kbuildsycoca6 >/dev/null 2>&1 || true

# Gerekli kütüphaneleri kontrol et
python3 - <<'EOF'
import gi
missing = []
def has(ns, ver):
    try:
        gi.require_version(ns, ver)
        __import__("gi.repository." + ns)
        return True
    except (ValueError, ImportError):
        return False
for ns, ver in (("Gtk", "3.0"), ("GtkLayerShell", "0.1")):
    if not has(ns, ver):
        missing.append(ns)
if not (has("AppIndicator3", "0.1") or has("AyatanaAppIndicator3", "0.1")):
    missing.append("AppIndicator3")
if missing:
    print("Uyarı: eksik kütüphaneler:", ", ".join(missing))
    print("  GtkLayerShell → gtk-layer-shell (yalnızca Wayland için), "
          "AppIndicator3 → libappindicator-gtk3")
EOF

echo "Glance kuruldu: $BIN -> $DIR/glance"
echo "Uygulama menüsünden 'Glance' ile ya da terminalden 'glance' ile açabilirsiniz."
