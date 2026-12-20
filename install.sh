#!/usr/bin/env zsh
# glintline installer - https://github.com/yshaish1/glintline
#   ./install.sh                  install (or: curl -fsSL https://raw.githubusercontent.com/yshaish1/glintline/main/install.sh | zsh)
#   ./install.sh --no-terminal    skip the macOS Terminal.app profile
#   ./install.sh --uninstall      put your old ~/.zshrc back
emulate -L zsh
setopt err_exit
local repo=https://github.com/yshaish1/glintline
local rc=${ZDOTDIR:-$HOME}/.zshrc
local dir=${0:A:h} terminal=1 mark='# glintline'

say()  { print -P "%F{#a78bfa}●%f $*" }
warn() { print -P "%F{#e8875a}●%f $*" }

for arg; do
  case $arg in
    --no-terminal) terminal=0 ;;
    --uninstall|--undo)
      local last=( $rc.glintline-backup-*(N.om[1]) )
      (( $#last )) || { warn "No backup of $rc found."; exit 1 }
      cp $last $rc
      local link=${ZSH_CUSTOM:-${ZSH:-$HOME/.oh-my-zsh}/custom}/themes/glintline.zsh-theme
      # Only remove the link if the restored .zshrc no longer uses glintline.
      [[ -L $link ]] && ! grep -q 'glintline' $rc && rm -f $link
      say "Restored $last. Open a new tab to see your old prompt."
      exit ;;
    -h|--help) sed -n '2,5p' ${0:A}; exit ;;
    *) warn "Unknown option: $arg"; exit 1 ;;
  esac
done

# Piped from curl: get the repo first.
if [[ ! -f $dir/glintline.zsh-theme ]]; then
  dir=${GLINTLINE_HOME:-$HOME/.glintline}
  if [[ -d $dir/.git ]]; then git -C $dir pull -q --ff-only
  else git clone -q --depth 1 $repo $dir; fi
  say "Downloaded glintline to $dir"
fi

touch $rc
cp $rc $rc.glintline-backup-$(date +%Y%m%d-%H%M%S)
say "Backed up $rc"

# Turn off prompts that would draw over glintline.
local -a off=(
  '/^[^#]*p10k-instant-prompt/,/^fi$/' # Powerlevel10k instant prompt block
  '/source.*\.p10k\.zsh/'          # ~/.p10k.zsh
  '/powerlevel10k\.zsh-theme/'     # p10k loaded without oh-my-zsh
  '/starship init zsh/'            # Starship
  '/oh-my-posh init zsh/'          # Oh My Posh
)
local range
for range in $off; do
  sed -i.tmp "${range} s|^\\([^#]\\)|#glintline-off# \\1|" $rc
done
rm -f $rc.tmp
grep -q '^#glintline-off#' $rc && say "Turned off your old prompt (lines marked #glintline-off#)"

local omz=${ZSH:-$HOME/.oh-my-zsh}
if [[ -d $omz ]] && grep -q '^ZSH_THEME=' $rc; then
  local themes=${ZSH_CUSTOM:-$omz/custom}/themes
  mkdir -p $themes
  ln -sfn $dir/glintline.zsh-theme $themes/glintline.zsh-theme
  sed -i.tmp 's|^ZSH_THEME=.*|ZSH_THEME="glintline"|' $rc && rm -f $rc.tmp
  say "oh-my-zsh: ZSH_THEME=\"glintline\""
elif ! grep -qF "$dir/glintline.zsh-theme" $rc; then
  print "\n$mark\nsource \"$dir/glintline.zsh-theme\"" >> $rc
  say "Added glintline to the end of $rc"
fi

# macOS Terminal.app: add the matching profile and make it the default.
if (( terminal )) && [[ $OSTYPE == darwin* && $TERM_PROGRAM == Apple_Terminal ]]; then
  open -g $dir/terminals/Glintline.terminal
  sleep 1
  defaults write com.apple.Terminal "Default Window Settings" -string Glintline
  defaults write com.apple.Terminal "Startup Window Settings" -string Glintline
  say "Terminal.app: added the Glintline profile and made it the default"
elif [[ $TERM_PROGRAM != Apple_Terminal ]]; then
  say "Matching colors for your terminal: $dir/terminals (see the README)"
fi

say "Done. Open a new tab, or run: exec zsh"
