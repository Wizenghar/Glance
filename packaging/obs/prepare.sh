#!/usr/bin/env bash
# openSUSE Build Service (OBS) için yükleme klasörünü hazırlar:
#   packaging/obs/out/  ->  glance-<sürüm>.tar.gz, glance.spec, glance.dsc, debian.*
# Kaynak arşivi son commit'ten (HEAD) üretilir; önce değişiklikleri commit edin.
# Sonra:  osc checkout home:<kullanıcı>/glance  →  out/ içeriğini oraya kopyala  →  osc addremove && osc commit
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="$ROOT/packaging/obs/out"
V="$(make -s -C "$ROOT" version)"
rm -rf "$OUT" && mkdir -p "$OUT"

git -C "$ROOT" archive --prefix="glance-$V/" -o "$OUT/glance-$V.tar.gz" HEAD

# RPM: sürüm satırını güncelle
sed "s/^Version:.*/Version:        $V/" "$ROOT/packaging/glance.spec" > "$OUT/glance.spec"

# Debian: OBS "debtransform" debian.<dosya> adlarını debian/<dosya> olarak açar
for f in control rules changelog copyright; do
    cp "$ROOT/packaging/debian/$f" "$OUT/debian.$f"
done
DEBVER="$(sed -n '1s/^glance (\(.*\)).*/\1/p' "$ROOT/packaging/debian/changelog")"
MAINT="$(sed -n 's/^Maintainer: //p' "$ROOT/packaging/debian/control")"
cat > "$OUT/glance.dsc" <<DSC
Format: 1.0
Source: glance
Version: $DEBVER
Binary: glance
Maintainer: $MAINT
Architecture: all
Homepage: https://github.com/Wizenghar/Glance
Build-Depends: debhelper-compat (= 13)
Debtransform-Tar: glance-$V.tar.gz
DSC

if [ "${DEBVER%-*}" != "$V" ]; then
    echo "Uyarı: debian/changelog sürümü ($DEBVER) glance sürümüyle ($V) uyuşmuyor." >&2
fi
echo "Hazır: $OUT"
ls -1 "$OUT"
