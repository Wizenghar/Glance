#!/usr/bin/env python3
"""Glance overlay'ini, örnek bir masaüstü üzerinde PNG olarak çizer.

Overlay, Glance'in kullandığı CSS ve varsayılan ayarlarla çizilir; arka plandaki
masaüstü ve editör penceresi temsilîdir.

Kullanım: overlay_shot.py <glance> <çıktı.png> <tr|en>
"""
import sys, runpy, math
glance, outfile, lang = sys.argv[1:4]
g = runpy.run_path(glance, run_name="glance_shot")
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk
import cairo

if lang == "en":
    entries = [("› ", "add a dark mode toggle to the settings page"),
               ("⚙ ", "Read src/settings.tsx"),
               ("⚙ ", "Edit src/settings.tsx"),
               ("⚙ ", "Bash npm test"),
               ("Claude: ", "Added a dark mode switch to the settings page and saved the choice in localStorage. All 42 tests pass.")]
else:
    entries = [("› ", "ayarlar sayfasına karanlık mod düğmesi ekle"),
               ("⚙ ", "Read src/settings.tsx"),
               ("⚙ ", "Edit src/settings.tsx"),
               ("⚙ ", "Bash npm test"),
               ("Claude: ", "Ayarlar sayfasına karanlık mod düğmesi ekledim, seçim localStorage'a kaydediliyor. 42 testin hepsi geçti.")]
cfg = dict(g["DEFAULTS"]); cfg["wrap_width"] = 52
text = g["render_entries"](entries, cfg)

W, H, M = 1280, 720, 20
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
cr = cairo.Context(surf)
# masaüstü arka planı
grad = cairo.LinearGradient(0, 0, W, H)
grad.add_color_stop_rgb(0, 0.10, 0.14, 0.25)
grad.add_color_stop_rgb(1, 0.30, 0.16, 0.32)
cr.set_source(grad); cr.paint()

def rrect(x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()
# soyut bir editör penceresi
rrect(400, 70, 820, 560, 10); cr.set_source_rgb(0.12, 0.13, 0.16); cr.fill()
rrect(400, 70, 820, 34, 10); cr.set_source_rgb(0.19, 0.20, 0.24); cr.fill()
cr.rectangle(400, 90, 820, 14); cr.fill()
for i, c in enumerate([(0.93, 0.42, 0.37), (0.96, 0.75, 0.31), (0.38, 0.79, 0.42)]):
    cr.set_source_rgb(*c); cr.arc(422 + i * 22, 87, 6, 0, 2 * math.pi); cr.fill()
import random
random.seed(5)
cols = [(0.55, 0.62, 0.95), (0.85, 0.55, 0.75), (0.6, 0.8, 0.6), (0.6, 0.6, 0.65)]
y = 130
while y < 610:
    x = 430 + random.choice([0, 0, 24, 24, 48])
    for _ in range(random.randint(1, 4)):
        w = random.randint(30, 140)
        if x + w > 1190: break
        cr.set_source_rgba(*random.choice(cols), 0.75)
        rrect(x, y, w, 10, 4); cr.fill()
        x += w + 12
    y += 24
# panel
cr.set_source_rgba(0.08, 0.09, 0.12, 0.92); cr.rectangle(0, H - 44, W, 44); cr.fill()

# overlay: daemon ile aynı CSS
css = Gtk.CssProvider()
Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), css,
                                         Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
css.load_from_data(("""
    label { background-color: rgba(10,10,15,%.2f); color: %s; font-family: monospace;
            font-size: %dpx; font-weight: bold; padding: 8px 12px; border-radius: 6px; }
""" % (cfg["bg_opacity"] / 100, cfg["text_color"], cfg["font_size"])).encode())
ow = Gtk.OffscreenWindow()
label = Gtk.Label(label=text, xalign=0)
ow.add(label); ow.show_all()
while Gtk.events_pending(): Gtk.main_iteration()
a = label.get_allocation()
cr.save(); cr.translate(W - M - a.width, M); label.draw(cr); cr.restore()
surf.write_to_png(outfile)
