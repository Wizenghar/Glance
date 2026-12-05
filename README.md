# Glance

**English** | [Türkçe](README.tr.md)

A semi-transparent text box that sits on top of every window, in a screen corner
like an FPS counter. Mouse clicks pass straight through to the window underneath.

Written for KDE Plasma (Wayland); tested on Bazzite / Fedora Kinoite. Also runs in X11
sessions (see [Desktop support](#desktop-support)).

![Glance showing a Claude Code session in the top-right corner](docs/screenshots/overlay-en.png)

| General | Source | Shortcuts |
|---|---|---|
| ![General tab](docs/screenshots/settings-general-en.png) | ![Source tab](docs/screenshots/settings-source-en.png) | ![Shortcuts tab](docs/screenshots/settings-shortcuts-en.png) |

## What can it show?

| Source | Description |
|---|---|
| **App / Claude** | Text typed in the settings window or written with `glance write` |
| **Text file** | Updates every time the chosen file is saved (optionally only the last N lines) |
| **AI session** | Latest messages and tool calls of a Claude Code, Codex or OpenCode session; *Automatic* follows the most recently used one |
| **Terminal command** | Runs a command at an interval and shows its output (`sensors`, `uptime`, `tmux capture-pane -p` …) |
| **Konsole terminal** | Mirrors an open Konsole tab over D-Bus, without typing anything into the terminal |

### AI session extras

Above the messages, Glance can show (each can be turned off in *Source → Extra info*):

- **Status line:** whether the assistant is working, waiting for you or may need
  approval; how full its context window is; and for Codex the 5-hour and weekly
  usage limits.
- **Other active sessions:** when more than one Claude Code / Codex / OpenCode session
  is open in a terminal, a short list of all of them (`▸` marks the one shown).
  Closed sessions aren't listed; the followed one shows as idle once its terminal closes.
  Context fill and limits appear in the list only while the status line is on.
- **Highlight:** an orange frame around the box while the followed assistant is
  waiting for you. It turns off after 1, 5 (default), 10 or 30 minutes.

| | Waiting / working | Context fill | Usage limits |
|---|---|---|---|
| Claude Code | ✓ | ✓ (window size from the model name) | — (not stored locally) |
| Codex | ✓ | ✓ | ✓ 5-hour and weekly |
| OpenCode | ✓ | token count only | — |

"May need approval" means a tool call has had no result for 15 seconds: either a
permission prompt or a long-running command.

## Installation

```bash
git clone https://github.com/Wizenghar/Glance.git
cd Glance
./install.sh
```

- `~/.local/bin/glance` becomes a symlink to the `glance` script in this folder, so
  changes to the project take effect immediately (just restart Glance).
- A **Glance** entry is added to the application menu, along with AppStream metadata
  (`glance.metainfo.xml`, app ID `io.github.wizenghar.Glance`) for software centers.

To uninstall: `./uninstall.sh` (including settings: `./uninstall.sh --hepsi`).

### Packages

- **AppImage:** download `Glance-<version>-x86_64.AppImage` from the
  [releases page](https://github.com/Wizenghar/Glance/releases), make it executable and run
  it. It bundles Python and GTK, so nothing else is needed. (Built automatically for each
  release.)
- **System-wide install / packagers:** `make install PREFIX=/usr` (data goes to
  `/usr/share/glance`). Fedora RPM and Debian package recipes are in
  [`packaging/`](packaging/README.md).

### Requirements

- Python 3, PyGObject, GTK 3
- `gtk-layer-shell` (keeps the window above everything on Wayland; not needed on X11)
- `libappindicator-gtk3` (system tray icon; without it Glance runs without an icon)
- Konsole 23.08+ for the Konsole source (`getAllDisplayedText` D-Bus method)

### Desktop support

| Desktop | Overlay | Global shortcuts |
|---|---|---|
| KDE Plasma (Wayland) | ✓ layer-shell | ✓ |
| Sway, Hyprland, niri, Wayfire, labwc, COSMIC | ✓ layer-shell (untested) | — |
| X11 sessions (Xfce, Cinnamon, MATE, GNOME on Xorg, KDE X11…) | ✓ always-on-top window | KDE X11 only |
| GNOME (Wayland) | ⚠ normal window, may go behind others | — |

On X11 the window is a click-through, unfocusable "notification" window kept above
others; transparency needs a compositor. On desktops without global shortcuts, bind
`glance toggle` in the desktop's own keyboard settings. The X11 path was tested under
XWayland on KDE, not on a native Xorg desktop.

## Usage

```bash
glance                      # settings window (starts Glance if it isn't running)
glance start                # start only the overlay, in the background
glance write "text"         # replace the on-screen text
glance append "line"        # add a line at the bottom
glance clear                # clear the text (the box hides)
glance toggle               # hide / show
glance source app|file|claude|command|terminal
glance quit                 # quit Glance
glance --version            # show the version
```

The Turkish commands (`ayarlar`, `baslat`, `yaz`, `ekle`, `sil`, `goster-gizle`,
`kaynak`, `kapat`) work too.

While Glance is running, an icon appears in the system tray. Its menu opens the
settings, temporarily hides the overlay, switches the source or quits Glance.

### Settings window

- **General:** language, 9 positions (corners, edge centers, screen center),
  background opacity, font size, margin, text and background color
- **Source:** what to show and its options. For *Terminal command*, the ⌄ button next
  to the command box opens a list of ready-made commands (uptime, memory, disk,
  temperatures, NVIDIA GPU, top processes, …); only installed ones are listed. The list is
  editable: remove entries with −, add the command in the box under a name of your choice,
  or restore the default list.
- **Text:** write / preview the on-screen text
- **Shortcuts:** global keyboard shortcuts (see below)
- **Language:** Automatic (system language), Türkçe, English, Deutsch, Español,
  Français, Português (Brasil), Русский or 简体中文 (translations in `locale/`).
  Glance restarts itself
  when it changes; the tray menu and the shortcut names in KDE follow the language.

### Keyboard shortcuts

| Action | Default |
|---|---|
| Show / hide | `Meta+Ctrl+G` (Super+Ctrl+G) |
| Open settings | `Meta+Ctrl+O` (Super+Ctrl+O) |
| Next source | `Ctrl+Shift+↑` |

Click a shortcut button and press the new key combination (Esc: cancel,
Backspace: remove). Shortcuts are registered with KDE's KGlobalAccel service; they
work everywhere while Glance is running and can also be changed under
*System Settings → Keyboard → Shortcuts → Glance*. If the chosen key is already used
by another shortcut, the settings window warns you, and the **Take over** button
takes the key from the other shortcut.

## Logo

`assets/glance.svg` (application icon) and `assets/glance-symbolic.svg` (monochrome
tray icon; follows the panel color via KDE's `ColorScheme-Text` class). The logo was
designed by Codex CLI: an eye, a rounded square as the pupil and a small square in
the corner (the overlay box in the corner of the screen).

## Screenshots

`./tools/screenshots/make.sh` regenerates the images in `docs/screenshots/` (Turkish and
English). It doesn't capture your screen: the windows are drawn offscreen with a
temporary `HOME`, so no personal settings, sessions or terminal contents end up in them.

## Files

| Path | Contents |
|---|---|
| `~/.config/glance.json` | Settings |
| `~/.cache/glance.txt` | Text of the *App* source |
| `~/.cache/glance.pid` | Process ID of the running overlay |

## How it works

- **Overlay:** a GTK window placed on Wayland's *overlay* layer with `gtk-layer-shell`.
  Its input region is empty, so clicks go to the window below. Only one instance
  runs at a time (`flock`).
- **Settings changes:** the overlay watches the settings file; changes made in the
  settings window apply instantly.
- **Claude Code:** `~/.claude/projects/*/*.jsonl` conversation logs
- **Codex:** `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`
- **OpenCode:** `~/.local/share/opencode/opencode.db` (SQLite, opened read-only)
- **Konsole:** `org.kde.konsole.Session.getAllDisplayedText` on the
  `org.kde.konsole-*` D-Bus services

## Known limitations

- Shortcuts only work on KDE Plasma and while Glance is running.
- It may not appear over exclusive-fullscreen games; it does appear in windowed /
  borderless mode. For in-game FPS, use MangoHud.
- The text file source updates when the editor **saves** the file.
- Terminals other than Konsole need tmux + the *Terminal command* source.
- If the Claude Code / Codex / OpenCode log formats change, that source may appear empty.
- Claude Code's usage limits aren't stored locally, so Glance can't show them.

## License

MIT — see [LICENSE](LICENSE).
