# Glance

[English](README.md) | **Türkçe**

Ekranın üstünde, tüm pencerelerin önünde duran yarı saydam bir yazı kutusu.
FPS sayaçları gibi köşede durur, fare tıklamalarını alttaki pencereye geçirir.

KDE Plasma (Wayland) için yazıldı; Bazzite / Fedora Kinoite üzerinde test edildi. X11
oturumlarında da çalışır (bkz. [Masaüstü desteği](#masaüstü-desteği)).

![Sağ üst köşede bir Claude Code oturumunu gösteren Glance](docs/screenshots/overlay-tr.png)

| Genel | Kaynak | Kısayollar |
|---|---|---|
| ![Genel sekmesi](docs/screenshots/settings-general-tr.png) | ![Kaynak sekmesi](docs/screenshots/settings-source-tr.png) | ![Kısayollar sekmesi](docs/screenshots/settings-shortcuts-tr.png) |

## Ne gösterebilir?

| Kaynak | Açıklama |
|---|---|
| **Uygulama / Claude** | Ayarlar penceresinden ya da `glance yaz` komutuyla yazılan metin |
| **Metin dosyası** | Seçilen dosya her kaydedildiğinde güncellenir (son N satır seçilebilir) |
| **Yapay zeka oturumu** | Claude Code, Codex veya OpenCode oturumunun son mesajları; *Otomatik* en son kullanılanı izler |
| **Terminal komutu** | Bir komutu belirli aralıkla çalıştırıp çıktısını gösterir (`sensors`, `uptime`, `tmux capture-pane -p` …) |
| **Konsole terminali** | Açık bir Konsole sekmesinin ekranını, terminale hiçbir şey yazmadan D-Bus üzerinden gösterir |

### Yapay zeka oturumu ek bilgileri

Glance mesajların üstünde şunları gösterebilir (her biri *Kaynak → Ek bilgiler*'den
kapatılabilir):

- **Durum satırı:** asistan çalışıyor mu, sizi mi bekliyor, onay mı bekliyor olabilir;
  bağlam penceresinin ne kadarı dolu; Codex için 5 saatlik ve haftalık kullanım limitleri.
- **Diğer etkin oturumlar:** terminalde açık birden fazla Claude Code / Codex /
  OpenCode oturumu varsa hepsinin kısa listesi (`▸` gösterilen oturumu işaretler).
  Kapatılmış oturumlar listelenmez; izlenen oturumun terminali kapanınca "boşta" görünür.
  Bağlam doluluğu ve limitler listede yalnızca durum satırı açıkken görünür.
- **Vurgu:** izlenen asistan sizi beklerken kutunun çevresinde turuncu çerçeve.
  1, 5 (varsayılan), 10 ya da 30 dakika sonra söner.

| | Bekliyor / çalışıyor | Bağlam doluluğu | Kullanım limiti |
|---|---|---|---|
| Claude Code | ✓ | ✓ (pencere boyutu model adından) | — (yerelde kayıtlı değil) |
| Codex | ✓ | ✓ | ✓ 5 saatlik ve haftalık |
| OpenCode | ✓ | yalnızca token sayısı | — |

"Onay bekliyor olabilir", bir araç çağrısının 15 saniyedir sonuç vermediği anlamına
gelir: ya bir izin sorusu ya da uzun süren bir komut.

## Kurulum

```bash
./install.sh
```

- `~/.local/bin/glance` bu klasördeki `glance` dosyasına bağlanır; projede yapılan
  değişiklikler hemen geçerli olur (çalışan Glance'i yeniden başlatmak yeterli).
- Uygulama menüsüne **Glance** kısayolu eklenir; yazılım merkezleri için AppStream
  tanımı da kurulur (`glance.metainfo.xml`, uygulama kimliği `io.github.wizenghar.Glance`).

Kaldırmak için `./uninstall.sh` (ayarlarla birlikte: `./uninstall.sh --hepsi`).

### Paketler

- **AppImage:** [sürümler sayfasından](https://github.com/Wizenghar/Glance/releases)
  `Glance-<sürüm>-x86_64.AppImage` dosyasını indirin, çalıştırılabilir yapıp açın. Python ve
  GTK içinde olduğu için başka bir şey gerekmez. (Her sürümde otomatik derlenir.)
- **Sistem geneli kurulum / paketçiler:** `make install PREFIX=/usr` (veriler
  `/usr/share/glance` altına). Fedora RPM ve Debian paketi tarifleri
  [`packaging/`](packaging/README.md) klasöründe.

### Gereksinimler

- Python 3, PyGObject, GTK 3
- `gtk-layer-shell` (Wayland'de pencereyi her şeyin üstünde tutmak için; X11'de gerekmez)
- `libappindicator-gtk3` (sistem tepsisi simgesi; yoksa Glance simgesiz çalışır)
- Konsole kaynağı için Konsole 23.08+ (`getAllDisplayedText` D-Bus metodu)

### Masaüstü desteği

| Masaüstü | Overlay | Genel kısayollar |
|---|---|---|
| KDE Plasma (Wayland) | ✓ layer-shell | ✓ |
| Sway, Hyprland, niri, Wayfire, labwc, COSMIC | ✓ layer-shell (denenmedi) | — |
| X11 oturumları (Xfce, Cinnamon, MATE, Xorg'da GNOME, KDE X11…) | ✓ her zaman üstte pencere | yalnızca KDE X11 |
| GNOME (Wayland) | ⚠ normal pencere, diğerlerinin altında kalabilir | — |

X11'de pencere, tıklamaları geçiren, odak almayan ve diğerlerinin üstünde tutulan bir
"bildirim" penceresidir; saydamlık için bir compositor gerekir. Genel kısayolu olmayan
masaüstlerinde masaüstünün kendi klavye ayarlarından `glance goster-gizle` komutuna tuş
atayın. X11 yolu KDE üzerinde XWayland ile denendi, gerçek bir Xorg masaüstünde değil.

## Kullanım

```bash
glance                      # ayarlar penceresi (Glance kapalıysa başlatır)
glance baslat               # yalnızca overlay'i arka planda başlat
glance yaz "metin"          # ekrandaki metni değiştir
glance ekle "satır"         # alta satır ekle
glance sil                  # metni temizle (kutu gizlenir)
glance kaynak app|file|claude|command|terminal
glance kapat                # Glance'i kapat
glance --version            # sürümü göster
```

İngilizce komutlar da çalışır: `start`, `write`, `append`, `clear`, `toggle`,
`source`, `quit`. Gizle/göster için: `glance goster-gizle` (ya da `glance toggle`).

Glance çalışırken sistem tepsisinde bir simge görünür. Menüsünden ayarlar açılır,
overlay geçici gizlenir, kaynak değiştirilir ya da Glance kapatılır.

### Ayarlar penceresi

- **Genel:** 9 konum (köşeler, kenar ortaları, ekran ortası), arka plan opaklığı,
  yazı boyutu, kenar boşluğu, yazı ve arka plan rengi
- **Kaynak:** gösterilecek kaynak ve ona ait seçenekler. *Terminal komutu* seçiliyken
  komut kutusunun yanındaki ⌄ düğmesi hazır komutların listesini açar (çalışma süresi,
  bellek, disk, sıcaklıklar, NVIDIA ekran kartı, en çok işlemci kullananlar …);
  yalnızca sistemde yüklü olanlar listelenir. Liste düzenlenebilir: − ile komut silinir,
  kutudaki komut istediğiniz bir adla eklenir, tek tıkla varsayılan listeye dönülür.
- **Metin:** ekrandaki metni yazma / önizleme
- **Kısayollar:** genel klavye kısayolları (aşağıya bakın)
- **Dil:** Otomatik (sistem dili), Türkçe, English, Deutsch, Español, Français,
  Português (Brasil), Русский veya 简体中文 (çeviriler `locale/` klasöründe).
  Değişince Glance kendini
  yeniden başlatır; tepsi menüsü ve KDE'deki kısayol adları da dile uyar.

### Klavye kısayolları

| Eylem | Varsayılan |
|---|---|
| Göster / gizle | `Meta+Ctrl+G` (Süper+Ctrl+G) |
| Ayarları aç | `Meta+Ctrl+O` (Süper+Ctrl+O) |
| Sonraki kaynak | `Ctrl+Shift+↑` |

Kısayol düğmesine tıklayıp yeni tuş kombinasyonuna basın (Esc: iptal,
Backspace: kaldır). Kısayollar KDE'nin KGlobalAccel servisine kaydedilir; Glance
çalışırken her yerde çalışır ve *Sistem Ayarları → Klavye → Kısayollar → Glance*
altından da değiştirilebilir. Seçilen tuş başka bir kısayolda kullanılıyorsa ayarlar
penceresi uyarır ve **Devral** düğmesiyle tuş diğer kısayoldan alınabilir.

## Logo

`assets/glance.svg` (uygulama simgesi) ve `assets/glance-symbolic.svg` (tek renkli
tepsi simgesi; KDE `ColorScheme-Text` sınıfıyla panel rengine uyar). Logoyu Codex CLI
tasarladı: göz, gözbebeği olarak yuvarlak kare ve köşedeki küçük kare
(ekranın köşesindeki overlay kutusu).

## Ekran görüntüleri

`./tools/screenshots/make.sh`, `docs/screenshots/` altındaki görüntüleri (Türkçe ve
İngilizce) yeniden oluşturur. Ekranınızın görüntüsünü almaz: pencereler geçici bir
`HOME` ile görünmeden çizilir, böylece görüntülere kişisel ayar, oturum ya da terminal
içeriği girmez.

## Dosyalar

| Yol | İçerik |
|---|---|
| `~/.config/glance.json` | Ayarlar |
| `~/.cache/glance.txt` | *Uygulama* kaynağının metni |
| `~/.cache/glance.pid` | Çalışan overlay'in süreç numarası |

## Nasıl çalışır?

- **Overlay:** `gtk-layer-shell` ile Wayland'in *overlay* katmanına yerleşen bir GTK
  penceresi. Giriş bölgesi boş bırakıldığı için tıklamalar alttaki pencereye geçer.
  Aynı anda yalnızca bir örnek çalışır (`flock`).
- **Ayar değişiklikleri:** Overlay ayar dosyasını izler; ayarlar penceresindeki
  değişiklikler anında uygulanır.
- **Claude Code:** `~/.claude/projects/*/*.jsonl` konuşma kayıtları
- **Codex:** `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`
- **OpenCode:** `~/.local/share/opencode/opencode.db` (SQLite, salt okunur açılır)
- **Konsole:** `org.kde.konsole-*` D-Bus servislerindeki
  `org.kde.konsole.Session.getAllDisplayedText`

## Bilinen sınırlamalar

- Kısayollar yalnızca KDE Plasma'da ve Glance çalışırken etkindir.

- Tam ekran (exclusive fullscreen) oyunlarda görünmeyebilir; pencereli / kenarlıksız
  modda görünür. Oyun içi FPS için MangoHud kullanın.
- Metin dosyası kaynağı, editör dosyayı **kaydettiğinde** güncellenir.
- Konsole dışındaki terminaller için tmux + *Terminal komutu* kaynağı gerekir.
- Claude Code / Codex / OpenCode kayıt biçimleri değişirse ilgili kaynak boş görünebilir.
- Claude Code'un kullanım limitleri yerelde kayıtlı olmadığı için Glance bunları gösteremez.

## Lisans

MIT — ayrıntılar için [LICENSE](LICENSE) dosyasına bakın.
