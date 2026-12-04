#!/usr/bin/env python3
"""Glance ayarlar penceresinin sekmelerini PNG olarak çizer.

Gerçek ayarlar penceresi açılır ama ekranın görüntüsü alınmaz: her sekme
GTK'nin kendisine çizdirilir. make.sh bunu geçici bir HOME ile çalıştırır,
böylece görüntülerde kişisel ayar, oturum ya da terminal bilgisi bulunmaz.

Kullanım: HOME=<geçici klasör> settings_shots.py <glance> <çıktı klasörü> <tr|en>
"""
import json
import os
import runpy
import sys

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import GLib, Gtk  # noqa: E402
import cairo  # noqa: E402

glance, out, lang = sys.argv[1:4]
home = os.environ["HOME"]
os.makedirs(home + "/.config", exist_ok=True)
os.makedirs(home + "/.cache", exist_ok=True)
with open(home + "/.config/glance.json", "w") as f:
    json.dump({"lang": lang, "source_type": "claude", "agent": "auto"}, f)
open(home + "/.cache/glance.txt", "w").close()

# Sekme sırası → dosya adı (None: kaydedilmez; Metin sekmesinin önizlemesi boş kalır)
TABS = ["general", "source", None, "shortcuts"]


def find(widget, cls):
    if isinstance(widget, cls):
        return widget
    if isinstance(widget, Gtk.Container):
        for child in widget.get_children():
            found = find(child, cls)
            if found:
                return found


def shoot():
    win = next(w for w in Gtk.Window.list_toplevels() if w.get_title() == "Glance")
    nb = find(win, Gtk.Notebook)
    state = {"i": 0}

    def step():
        i = state["i"]
        if i >= min(nb.get_n_pages(), len(TABS)):
            Gtk.main_quit()
            return False
        nb.set_current_page(i)

        def snap():
            if TABS[i]:
                # odakta değilse GTK soluk (backdrop) çizer; etkin pencere gibi çiz
                win.unset_state_flags(Gtk.StateFlags.BACKDROP)
                a = win.get_allocation()
                surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, a.width, a.height)
                win.draw(cairo.Context(surf))
                path = os.path.join(out, "settings-%s-%s.png" % (TABS[i], lang))
                surf.write_to_png(path)
                print(path)
            state["i"] += 1
            GLib.idle_add(step)
            return False
        GLib.timeout_add(900, snap)  # sekmenin çizilmesini bekle
        return False

    step()
    return False


real_main = Gtk.main


def fake_main():
    GLib.timeout_add(1500, shoot)
    real_main()


Gtk.main = fake_main
sys.argv = [glance, "ayarlar"]
g = runpy.run_path(glance, run_name="glance_shot")
G = g["settings_app"].__globals__
G["start_daemon"] = lambda: False        # gerçek overlay başlatılmasın
G["running_pid"] = lambda: os.getpid()   # anahtar "açık" görünsün
# Kısayol durumu gerçek KDE ayarlarınıza bağlı olmasın: hep "Etkin" görünsün
G["kga_current_keys"] = lambda _bus, action: [
    G["qt_key"](G["load_config"]()["shortcuts"].get(action) or "")]
G["kga_owner"] = lambda _bus, _code: None
g["settings_app"]()
