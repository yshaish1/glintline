<div align="center">

# ● glintline

**A two-line zsh prompt with a glint of color, plus matching themes for your terminal.**

Calm and dark, with a few bright accents that tell you what you need: did it work, where am I, what changed, how long it took.

[![CI](https://github.com/yshaish1/glintline/actions/workflows/ci.yml/badge.svg)](https://github.com/yshaish1/glintline/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/yshaish1/glintline?color=a78bfa&label=release)](https://github.com/yshaish1/glintline/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-6fcf73)](LICENSE)
[![zsh 5.7+](https://img.shields.io/badge/zsh-5.7%2B-e5c07b?logo=gnubash&logoColor=white)](https://www.zsh.org)
[![oh-my-zsh](https://img.shields.io/badge/oh--my--zsh-ready-e8875a)](https://ohmyz.sh)
[![Homebrew](https://img.shields.io/badge/homebrew-yshaish1%2Ftap-6aa9f4?logo=homebrew&logoColor=white)](https://github.com/yshaish1/homebrew-tap)
[![Platforms](https://img.shields.io/badge/macOS%20%C2%B7%20Linux%20%C2%B7%20WSL-supported-5fc4c9)](#install)
[![Stars](https://img.shields.io/github/stars/yshaish1/glintline?style=flat&color=e5c07b)](https://github.com/yshaish1/glintline/stargazers)

<br>

<img src="assets/hero.svg" alt="glintline prompt: green dot, gold folder, green git branch, orange change count, blue ahead count, grey run time, and a purple prompt character" width="760">

</div>

<br>

## Contents

- [Why glintline](#why-glintline)
- [Install](#install)
- [Terminal colors](#terminal-colors)
- [What the prompt shows](#what-the-prompt-shows)
- [Settings](#settings)
- [Palette](#palette)
- [Uninstall](#uninstall)
- [FAQ](#faq)
- [Contributing](#contributing)

## Why glintline

- **Two lines, always the same place to type.** Info on top, a purple `>` below, so long paths and branch names never push your command across the screen.
- **Tells you what happened.** The dot turns red when a command fails, with `(→ exit 1)` next to it. Commands that take a second or more show their run time.
- **Git at a glance.** Branch, changed files, untracked files, commits ahead and behind, and detached HEAD, from a single fast `git status` call.
- **Knows where you are.** Shows your Python venv, and `user@host` when you're on SSH.
- **One palette everywhere.** The prompt, command highlighting, autosuggestions and your terminal's 16 colors all match.
- **No Nerd Font, no dependencies.** Just zsh. Works with any font, and looks best in SF Mono, JetBrains Mono or Menlo.
- **Small.** One ~150-line file you can read in two minutes.

<div align="center">
<img src="assets/states.svg" alt="Every prompt state: clean, changes and ahead, untracked file, detached HEAD, python venv, over ssh, slow command, failed command" width="760">
</div>

## Install

### Quick install

```sh
curl -fsSL https://raw.githubusercontent.com/yshaish1/glintline/main/install.sh | zsh
```

The installer:

1. Downloads glintline to `~/.glintline`.
2. Backs up your `~/.zshrc` (as `~/.zshrc.glintline-backup-<date>`).
3. With oh-my-zsh, sets `ZSH_THEME="glintline"`. Without it, adds one `source` line to the end of `~/.zshrc`.
4. Turns off Powerlevel10k, Starship or Oh My Posh if they're on, so they don't draw over glintline. It comments those lines out with `#glintline-off#`, and doesn't delete anything.
5. In macOS Terminal.app, adds the matching **Glintline** profile and makes it the default. Skip this with `--no-terminal`.

Prefer to read it first? It's [one short file](install.sh).

<details>
<summary><b>Homebrew</b></summary>

```sh
brew install yshaish1/tap/glintline
echo 'source "$(brew --prefix)/share/glintline/glintline.zsh-theme"' >> ~/.zshrc
```

Terminal color files are in `$(brew --prefix)/share/glintline/terminals`.
</details>

<details>
<summary><b>oh-my-zsh</b></summary>

```sh
git clone --depth 1 https://github.com/yshaish1/glintline ~/.glintline
ln -s ~/.glintline/glintline.zsh-theme ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/themes/glintline.zsh-theme
```

Then in `~/.zshrc`:

```sh
ZSH_THEME="glintline"
```
</details>

<details>
<summary><b>zinit</b></summary>

```sh
zinit light yshaish1/glintline
```
</details>

<details>
<summary><b>antidote</b></summary>

Add to `~/.zsh_plugins.txt`:

```
yshaish1/glintline
```
</details>

<details>
<summary><b>zplug</b></summary>

```sh
zplug "yshaish1/glintline", as:theme
```
</details>

<details>
<summary><b>Manual</b></summary>

```sh
git clone --depth 1 https://github.com/yshaish1/glintline ~/.glintline
echo 'source ~/.glintline/glintline.zsh-theme' >> ~/.zshrc
```
</details>

Then open a new tab, or run `exec zsh`.

## Terminal colors

The prompt brings its own colors, so it looks right in any terminal with 24-bit color. To make the rest of the terminal match (the background, `ls`, `git diff`, vim and so on), add the Glintline scheme from [`terminals/`](terminals):

| Terminal | File | How |
| --- | --- | --- |
| **Terminal.app** | [`Glintline.terminal`](terminals/Glintline.terminal) | Double-click it, then Settings > Profiles > Glintline > **Default**. Uses SF Mono 13. |
| **iTerm2** | [`Glintline.itermcolors`](terminals/Glintline.itermcolors) | Settings > Profiles > Colors > Color Presets > Import, then pick Glintline. |
| **Ghostty** | [`ghostty/Glintline`](terminals/ghostty/Glintline) | Copy to `~/.config/ghostty/themes/`, then add `theme = Glintline` to your config. |
| **Alacritty** | [`glintline.alacritty.toml`](terminals/glintline.alacritty.toml) | `general.import = ["~/.glintline/terminals/glintline.alacritty.toml"]` |
| **kitty** | [`glintline.kitty.conf`](terminals/glintline.kitty.conf) | `include ~/.glintline/terminals/glintline.kitty.conf` in `kitty.conf`. |
| **WezTerm** | [`Glintline.wezterm.toml`](terminals/Glintline.wezterm.toml) | Copy to `~/.config/wezterm/colors/`, then `config.color_scheme = "Glintline"`. |
| **Windows Terminal** | [`glintline.windows-terminal.json`](terminals/glintline.windows-terminal.json) | Paste into `"schemes"` in settings.json, then set `"colorScheme": "Glintline"`. |
| **VS Code** | [`glintline.vscode.json`](terminals/glintline.vscode.json) | Merge into your `settings.json`. Only changes the integrated terminal. |

## What the prompt shows

```
● (.venv) user@host ~/code/webapp on main ±2 ?1 ↑1 ↓3 · 3.4s (→ exit 1)
>
```

| Part | Color | Means |
| --- | --- | --- |
| `●` | green / red | the last command worked / failed |
| `(.venv)` | cyan | the active Python virtual environment |
| `user@host` | cyan | only over SSH |
| `~/code/webapp` | bold gold | the current folder, last 3 parts |
| `on main` | bold green | git branch, or the commit when HEAD is detached |
| `±2` | orange | changed files (staged or not) |
| `?1` | grey | untracked files |
| `↑1 ↓3` | blue | commits ahead of / behind the upstream branch |
| `· 3.4s` | grey | how long the last command took, from 1 second |
| `(→ exit 1)` | grey | exit code of a failed command |
| `>` | bold purple | where you type |

## Settings

Set any of these in `~/.zshrc` **before** glintline loads (before `source $ZSH/oh-my-zsh.sh` with oh-my-zsh):

| Variable | Default | What it does |
| --- | --- | --- |
| `GLINTLINE_SYMBOL` | `>` | The prompt character. Try `❯`, `→` or `$`. |
| `GLINTLINE_DOT` | `●` | The status dot. |
| `GLINTLINE_DIR_DEPTH` | `3` | How many folders to show. `0` shows the full path. |
| `GLINTLINE_MIN_DURATION` | `1` | Show the run time from this many seconds. |
| `GLINTLINE_NEWLINE` | `1` | Empty line before each prompt. `0` for a tighter look. |
| `GLINTLINE_GIT` | `1` | `0` turns off git info, for very large repos. |
| `GLINTLINE_HIGHLIGHT` | `1` | `0` keeps your own zsh-syntax-highlighting and autosuggestion colors. |
| `GLINTLINE_COLORS` | | Change any palette color, for example `GLINTLINE_COLORS=(purple '#c4b5fd' yellow '#fcd34d')`. |

Example:

```sh
GLINTLINE_SYMBOL='❯'
GLINTLINE_DIR_DEPTH=2
GLINTLINE_COLORS=(purple '#f0abfc')
ZSH_THEME="glintline"
```

## Palette

<div align="center">
<img src="assets/palette.svg" alt="glintline palette: purple a78bfa, yellow e5c07b, green 6fcf73, orange e8875a, red e5604f, blue 6aa9f4, cyan 5fc4c9, dim 8b8d98" width="760">
</div>

<br>

| | Hex | Used for |
| --- | --- | --- |
| Background | `#1b1c23` | terminal background |
| Foreground | `#e4e4e7` | text |
| Purple | `#a78bfa` | prompt character, cursor, keywords |
| Yellow | `#e5c07b` | folder, command options |
| Green | `#6fcf73` | success dot, branch, commands |
| Orange | `#e8875a` | changed files, strings |
| Red | `#e5604f` | failure dot, errors |
| Blue | `#6aa9f4` | ahead / behind, globs |
| Cyan | `#5fc4c9` | venv, SSH host |
| Dim | `#8b8d98` | details, run time |
| Ghost | `#5c5e6b` | autosuggestions, comments |

Everything comes from [`palette.json`](palette.json).

## Uninstall

```sh
~/.glintline/install.sh --uninstall
```

This puts back the `~/.zshrc` from before the install, which also turns your old prompt back on. To also remove the files: `rm -rf ~/.glintline`. Terminal.app keeps the Glintline profile until you delete it in Settings > Profiles.

## FAQ

<details>
<summary><b>Do I need a Nerd Font or Powerline font?</b></summary>

No. glintline only uses characters every font has: `● ± ↑ ↓ · →`.
</details>

<details>
<summary><b>The colors look off, or a bit flat.</b></summary>

Your terminal may not support 24-bit color. glintline then uses the nearest of 256 colors. If your terminal does support it, add `export COLORTERM=truecolor` to `~/.zshrc`. macOS Terminal.app (macOS 26 and later), iTerm2, Ghostty, kitty, WezTerm, Alacritty, Windows Terminal and VS Code all support it.
</details>

<details>
<summary><b>The prompt is slow in a huge repo.</b></summary>

glintline runs one `git --no-optional-locks status` per prompt, which is fast in almost every repo. In a monorepo with hundreds of thousands of files, set `GLINTLINE_GIT=0`.
</details>

<details>
<summary><b>Does it work with zsh-syntax-highlighting and zsh-autosuggestions?</b></summary>

Yes, and it colors both to match, whether they load before or after glintline. To keep your own colors, set `GLINTLINE_HIGHLIGHT=0`.
</details>

<details>
<summary><b>Does it work on Linux and WSL?</b></summary>

Yes. The prompt works with zsh 5.7 or newer on any system. The Terminal.app profile is macOS only. The other color schemes work wherever those terminals run.
</details>

## Contributing

Issues and pull requests are welcome.

- The prompt is [`glintline.zsh-theme`](glintline.zsh-theme).
- To change colors, edit [`palette.json`](palette.json), then run:
  ```sh
  python3 scripts/gen-terminals.py               # every terminal scheme
  swift scripts/make-terminal-profile.swift      # Terminal.app (macOS)
  python3 scripts/render-svg.py                  # README images, from the real prompt
  ```
- CI checks the syntax, renders every prompt state on macOS and Linux, and tests the installer.

## Credits

The look is inspired by the dark terminal interface of [Claude Code](https://claude.com/claude-code). glintline is an independent project, not affiliated with or endorsed by Anthropic.

<div align="center">
<br>
<sub>MIT © 2026 Yossi Shaish · If glintline makes your terminal nicer, a ⭐ helps others find it.</sub>
</div>
