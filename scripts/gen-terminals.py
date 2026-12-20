#!/usr/bin/env python3
"""Make every terminal color scheme in terminals/ from palette.json.
Terminal.app needs AppKit: run scripts/make-terminal-profile.swift for that one."""
import json, plistlib
from pathlib import Path

root = Path(__file__).resolve().parent.parent
p = json.loads((root / "palette.json").read_text())
out = root / "terminals"
out.mkdir(exist_ok=True)
a = p["ansi"]
names = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
header = "Glintline - https://github.com/yshaish1/glintline (generated from palette.json)"

def rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))

# iTerm2
def it(h):
    r, g, b = rgb(h)
    return {"Red Component": r, "Green Component": g, "Blue Component": b,
            "Alpha Component": 1.0, "Color Space": "sRGB"}
iterm = {f"Ansi {i} Color": it(c) for i, c in enumerate(a)}
iterm |= {"Background Color": it(p["background"]), "Foreground Color": it(p["foreground"]),
          "Bold Color": it(p["bold"]), "Cursor Color": it(p["cursor"]),
          "Cursor Text Color": it(p["cursor_text"]), "Selection Color": it(p["selection_background"]),
          "Selected Text Color": it(p["selection_foreground"]), "Link Color": it(a[4])}
(out / "Glintline.itermcolors").write_bytes(plistlib.dumps(iterm))

# Ghostty
(out / "ghostty").mkdir(exist_ok=True)
(out / "ghostty" / "Glintline").write_text("\n".join(
    [f"# {header}"] + [f"palette = {i}={c}" for i, c in enumerate(a)] + [
    f"background = {p['background']}", f"foreground = {p['foreground']}",
    f"cursor-color = {p['cursor']}", f"cursor-text = {p['cursor_text']}",
    f"selection-background = {p['selection_background']}",
    f"selection-foreground = {p['selection_foreground']}", ""]))

# Alacritty
al = [f"# {header}", "[colors.primary]", f'background = "{p["background"]}"',
      f'foreground = "{p["foreground"]}"', "", "[colors.cursor]", f'text = "{p["cursor_text"]}"',
      f'cursor = "{p["cursor"]}"', "", "[colors.selection]", f'text = "{p["selection_foreground"]}"',
      f'background = "{p["selection_background"]}"']
for sec, cols in (("normal", a[:8]), ("bright", a[8:])):
    al += ["", f"[colors.{sec}]"] + [f'{n} = "{c}"' for n, c in zip(names, cols)]
(out / "glintline.alacritty.toml").write_text("\n".join(al) + "\n")

# kitty
(out / "glintline.kitty.conf").write_text("\n".join(
    [f"# {header}", f"foreground {p['foreground']}", f"background {p['background']}",
     f"cursor {p['cursor']}", f"cursor_text_color {p['cursor_text']}",
     f"selection_foreground {p['selection_foreground']}",
     f"selection_background {p['selection_background']}", f"url_color {a[4]}"] +
    [f"color{i} {c}" for i, c in enumerate(a)]) + "\n")

# WezTerm
q = lambda cs: ", ".join(f'"{c}"' for c in cs)
(out / "Glintline.wezterm.toml").write_text("\n".join([
    f"# {header}", "[colors]", f"ansi = [{q(a[:8])}]", f"brights = [{q(a[8:])}]",
    f'background = "{p["background"]}"', f'foreground = "{p["foreground"]}"',
    f'cursor_bg = "{p["cursor"]}"', f'cursor_fg = "{p["cursor_text"]}"',
    f'cursor_border = "{p["cursor"]}"', f'selection_bg = "{p["selection_background"]}"',
    f'selection_fg = "{p["selection_foreground"]}"', "", "[metadata]", 'name = "Glintline"',
    'origin_url = "https://github.com/yshaish1/glintline"', ""]))

# Windows Terminal
wt_names = ["black", "red", "green", "yellow", "blue", "purple", "cyan", "white"]
wt = {"name": "Glintline", "background": p["background"], "foreground": p["foreground"],
      "cursorColor": p["cursor"], "selectionBackground": p["selection_background"]}
wt |= {n: c for n, c in zip(wt_names, a[:8])}
wt |= {"bright" + n.capitalize(): c for n, c in zip(wt_names, a[8:])}
(out / "glintline.windows-terminal.json").write_text(json.dumps(wt, indent=2) + "\n")

# VS Code integrated terminal
vs_names = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]
vs = {"terminal.background": p["background"], "terminal.foreground": p["foreground"],
      "terminalCursor.foreground": p["cursor"], "terminalCursor.background": p["cursor_text"],
      "terminal.selectionBackground": p["selection_background"]}
vs |= {f"terminal.ansi{n}": c for n, c in zip(vs_names, a[:8])}
vs |= {f"terminal.ansiBright{n}": c for n, c in zip(vs_names, a[8:])}
(out / "glintline.vscode.json").write_text(json.dumps({"workbench.colorCustomizations": vs}, indent=2) + "\n")

print("\n".join(sorted(str(f.relative_to(out)) for f in out.rglob("*") if f.is_file())))
