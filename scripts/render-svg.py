#!/usr/bin/env python3
"""Draw the README images in assets/ from the theme's real output.

Each prompt line comes from running glintline.zsh-theme in a throwaway git repo,
so the pictures always match the code. Typed commands are colored the way the
theme colors zsh-syntax-highlighting."""
import html, json, os, re, subprocess, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
P = json.loads((root / "palette.json").read_text())
C = P["prompt"]
FONT = "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SIZE, LINE, CHAR = 14, 22, 8.43   # px; CHAR is SF Mono's advance at 14px


# ---------- run the theme ----------
def sh(cmd, cwd, env=None):
    subprocess.run(cmd, cwd=cwd, env=env, shell=True, check=True, capture_output=True)

def make_repos(home: Path):
    g = "git -c user.name=demo -c user.email=demo@example.com"
    code = home / "code"
    sh("git init -q --bare -b main remote.git", home)
    code.mkdir()
    sh(f"git clone -q {home}/remote.git webapp", code)
    app = code / "webapp"
    for f in ("app.ts", "styles.css", "README.md"):
        (app / f).write_text("x\n")
    sh(f"{g} add -A && {g} commit -qm init && git push -q origin main", app)
    return app

def prompt_line(cwd, home, code=0, took=0.0, extra=""):
    script = f"""
      source {root}/glintline.zsh-theme
      {extra}
      _glint_start=$(( EPOCHREALTIME - {took} ))
      (exit {code}); _glint_precmd >/dev/null
      print -rnP -- "$_glint_line"
    """
    env = {"HOME": str(home), "PATH": os.environ["PATH"], "TERM": "xterm-256color",
           "COLORTERM": "truecolor", "LANG": "en_US.UTF-8"}
    out = subprocess.run(["zsh", "-f", "-c", script], cwd=cwd, env=env,
                         capture_output=True, text=True, check=True).stdout
    # never put this machine's user or host name in a public picture
    host = subprocess.run(["hostname", "-s"], capture_output=True, text=True).stdout.strip()
    return out.replace(f"{os.environ.get('USER', '')}@{host}", "demo@devbox")


# ---------- ANSI -> spans ----------
def spans(ansi):
    out, fg, bold = [], C["fg"], False
    for part in re.split(r"(\x1b\[[0-9;]*m)", ansi):
        if not part.startswith("\x1b"):
            if part: out.append((part, fg, bold))
            continue
        codes = [int(x) for x in part[2:-1].split(";") if x] or [0]
        i = 0
        while i < len(codes):
            c = codes[i]
            if c == 0: fg, bold = C["fg"], False
            elif c == 1: bold = True
            elif c == 22: bold = False
            elif c == 39: fg = C["fg"]
            elif c == 38 and codes[i + 1] == 2:
                fg = "#%02x%02x%02x" % tuple(codes[i + 2:i + 5]); i += 4
            i += 1
    return out

def typed(cmd):
    """Color a command the way the theme colors zsh-syntax-highlighting."""
    out = [(">", C["purple"], True), (" ", C["fg"], False)]
    for n, tok in enumerate(re.findall(r'"[^"]*"|\S+|\s+', cmd)):
        if tok.isspace(): out.append((tok, C["fg"], False))
        elif n == 0: out.append((tok, C["green"], True))
        elif tok.startswith("-"): out.append((tok, C["yellow"], False))
        elif tok.startswith('"'): out.append((tok, C["orange"], False))
        else: out.append((tok, C["fg"], False))
    return out

def plain(text, color="dim"):
    return [(text, C.get(color, color), False)]


# ---------- SVG ----------
def text_el(line, x, y):
    if not line: return ""
    t = "".join(
        f'<tspan fill="{c}"{" font-weight=\"700\"" if b else ""}>{html.escape(s)}</tspan>'
        for s, c, b in line)
    return f'<text x="{x}" y="{y}" xml:space="preserve">{t}</text>'

def width(line):
    return sum(len(s) for s, _, _ in line) * CHAR

def window(lines, title, cols=None, cursor=True):
    pad_x, top = 28, 52
    w = max(cols * CHAR if cols else 0, max(width(l) for l in lines)) + pad_x * 2
    h = top + len(lines) * LINE + 26
    body = [text_el(l, pad_x, top + 16 + i * LINE) for i, l in enumerate(lines)]
    if cursor:
        last = lines[-1]
        cx = pad_x + width(last)
        cy = top + (len(lines) - 1) * LINE + 1
        body.append(f'<rect x="{cx:.1f}" y="{cy}" width="{CHAR:.1f}" height="19" rx="1.5" fill="{P["cursor"]}">'
                    f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')
    dots = "".join(f'<circle cx="{22 + i * 20}" cy="20" r="6" fill="{c}"/>'
                   for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h}" viewBox="0 0 {w:.0f} {h}" font-family="{FONT}" font-size="{SIZE}">
<defs><linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26272f"/><stop offset="1" stop-color="#202129"/></linearGradient></defs>
<rect width="{w:.0f}" height="{h}" rx="12" fill="{P["background"]}"/>
<path d="M12 0h{w - 24:.0f}a12 12 0 0 1 12 12v28H0V12A12 12 0 0 1 12 0z" fill="url(#bar)"/>
<rect y="40" width="{w:.0f}" height="1" fill="#000" opacity=".35"/>
{dots}
<text x="{w / 2:.0f}" y="25" text-anchor="middle" fill="{C["dim"]}" font-size="12.5" font-family="-apple-system, 'Segoe UI', sans-serif">{html.escape(title)}</text>
<rect x=".5" y=".5" width="{w - 1:.0f}" height="{h - 1}" rx="11.5" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
{"".join(body)}
</svg>
'''

def palette_svg():
    sw = [("purple", "prompt"), ("yellow", "folder"), ("green", "ok · branch"), ("orange", "changes"),
          ("red", "failed"), ("blue", "ahead/behind"), ("cyan", "ssh · venv"), ("dim", "details")]
    cw, gap, w = 104, 12, 0
    w = len(sw) * (cw + gap) - gap + 48
    items = []
    for i, (k, label) in enumerate(sw):
        x = 24 + i * (cw + gap)
        items.append(f'<rect x="{x}" y="24" width="{cw}" height="64" rx="10" fill="{C[k]}"/>'
                     f'<text x="{x}" y="110" fill="{C["fg"]}" font-size="13" font-weight="700">{k}</text>'
                     f'<text x="{x}" y="128" fill="{C["dim"]}" font-size="12">{C[k]}</text>'
                     f'<text x="{x}" y="146" fill="{C["ghost"]}" font-size="12">{label}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="172" viewBox="0 0 {w} 172" font-family="{FONT}">
<rect width="{w}" height="172" rx="12" fill="{P["background"]}"/>
{"".join(items)}
</svg>
'''


def main():
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp).resolve()
        app = make_repos(home)
        g = "git -c user.name=demo -c user.email=demo@example.com"

        clean = prompt_line(app, home)
        built = prompt_line(app, home, took=3.4)
        (app / "app.ts").write_text("y\n"); (app / "styles.css").write_text("y\n")
        sh(f"{g} commit -qam wip && echo z > app.ts && echo z > styles.css", app)
        dirty = prompt_line(app, home)
        failed = prompt_line(app, home, code=1, took=1.1)

        hero = [
            spans(clean), typed("npm run build"),
            plain("  vite v6.0.3 building for production..."),
            plain("  ✓ 142 modules transformed.", "green"),
            plain("  dist/index.js  48.2 kB │ gzip: 15.1 kB"),
            [],
            spans(built), typed('git commit -m "ship the audio pipeline"'),
            plain("  [main 3f9c2e1] ship the audio pipeline"),
            plain("   2 files changed, 40 insertions(+), 2 deletions(-)"),
            [],
            spans(dirty), typed("python3 export.py --strict"),
            plain("  error: missing sample rate in audio/mix.py", "red"),
            [],
            spans(failed), [(">", C["purple"], True), (" ", C["fg"], False)],
        ]
        (root / "assets").mkdir(exist_ok=True)
        (root / "assets/hero.svg").write_text(window(hero, "zsh - ~/code/webapp", cols=72))

        # every state, one per line
        sh("git stash -q && git checkout -q --detach HEAD~1", app)
        detached = prompt_line(app, home)
        sh("git checkout -q main && git stash pop -q", app)
        (app / "notes.txt").write_text("n\n")
        untracked = prompt_line(app, home)
        venv = prompt_line(app, home, extra="VIRTUAL_ENV=$HOME/code/webapp/.venv")
        ssh = prompt_line(home, home, extra="SSH_CONNECTION=1")
        slow = prompt_line(app, home, took=187)
        rows = []
        for label, line in (("clean", clean), ("changes, ahead", dirty), ("untracked file", untracked),
                            ("detached HEAD", detached), ("python venv", venv), ("over ssh", ssh),
                            ("slow command", slow), ("failed command", failed)):
            rows.append((spans(line), label))
        col = max(int(width(r) / CHAR) for r, _ in rows) + 4
        states = [r + plain(" " * (col - int(width(r) / CHAR)) + f"# {label}", "ghost") for r, label in rows]
        (root / "assets/states.svg").write_text(window(states, "every state", cursor=False))
        (root / "assets/palette.svg").write_text(palette_svg())
    print("wrote assets/hero.svg, assets/states.svg, assets/palette.svg")


if __name__ == "__main__":
    main()
