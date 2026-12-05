# Paketleme

| Dosya | Ne için |
|---|---|
| `../Makefile` | Sistem geneli kurulum: `make install PREFIX=/usr DESTDIR=<kök>` (paketlerin hepsi bunu kullanır) |
| `glance.spec` | Fedora RPM tarifi |
| `debian/` | Debian / Ubuntu paketi (`dpkg-buildpackage -us -uc -b`) |
| `obs/prepare.sh` | openSUSE Build Service için yükleme klasörü üretir (`obs/out/`) |
| `appimage/AppImageBuilder.yml` | AppImage tarifi; `.github/workflows/appimage.yml` her sürümde derler |

Bağımlılıklar:
- Fedora: `python3-gobject gtk3 gtk-layer-shell` (+ önerilen `libappindicator-gtk3`)
- Debian/Ubuntu: `python3-gi python3-gi-cairo gir1.2-gtk-3.0 gir1.2-gtklayershell-0.1`
  (+ önerilen `gir1.2-ayatanaappindicator3-0.1`)

## Yeni sürümde güncellenecekler

1. `glance` → `VERSION`
2. `glance.spec` → `Version:` ve `%changelog`
3. `debian/changelog` → en üste yeni kayıt (`glance (X.Y.Z-1) unstable; ...`)
4. `glance.metainfo.xml` → `<releases>` içine yeni `<release>`
5. Commit + GitHub sürümü → AppImage kendiliğinden derlenip sürüme eklenir

## openSUSE Build Service (Fedora ve Debian paketleri)

İlk kurulum (bir kez):
1. https://build.opensuse.org adresinde hesap açın (ücretsiz).
2. `osc` aracını kurun (Fedora: `sudo dnf install osc`, ya da bir toolbox/distrobox içinde).
3. Kendi alanınızda `glance` adlı bir paket oluşturun:
   `osc meta pkg -e home:<kullanıcı> glance`
4. Projenin depolarını ekleyin (web arayüzü → Repositories → Add): örneğin
   Fedora 43/44, Debian 12/13, Ubuntu 24.04. `osc meta prj -e home:<kullanıcı>` ile de olur.

Her sürümde:
```bash
./packaging/obs/prepare.sh                  # son commit'ten obs/out/ üretir
osc checkout home:<kullanıcı> glance && cd home:<kullanıcı>/glance
rm -f ./* && cp ../../packaging/obs/out/* .
osc addremove && osc commit -m "Glance X.Y.Z"
```

Kullanıcılar için kurulum satırlarını OBS paket sayfasındaki "Download package" bağlantısı verir
(depo ekleme + `dnf install glance` / `apt install glance`).

Yerelde denendi (2026-12-05): RPM Fedora 44 kabında derlendi ve kuruldu; DEB Debian 12 kabında
derlendi, kuruldu, bağımlılıklar çözüldü. AppImage tarifi henüz GitHub Actions'ta çalıştırılmadı.
