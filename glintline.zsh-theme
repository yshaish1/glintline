# glintline - a two-line zsh prompt with a glint of color.
# https://github.com/yshaish1/glintline - MIT License
#
#   ● ~/code/app on main ±2 ↑1 · 3.4s (→ exit 1)
#   >
#
# Set any of these before the theme loads (all optional):
#   GLINTLINE_SYMBOL='>'        prompt character
#   GLINTLINE_DOT='●'           status dot (green = ok, red = failed)
#   GLINTLINE_DIR_DEPTH=3       folders shown in the path (0 = full path)
#   GLINTLINE_MIN_DURATION=1    show run time from this many seconds
#   GLINTLINE_NEWLINE=1         empty line before each prompt
#   GLINTLINE_GIT=1             git branch and status
#   GLINTLINE_HIGHLIGHT=1       color zsh-syntax-highlighting and zsh-autosuggestions
#   GLINTLINE_COLORS=(purple '#c4b5fd')   change any palette color

zmodload zsh/datetime
autoload -Uz add-zsh-hook
setopt prompt_subst

# Most modern terminals do 24-bit color; for the rest, use the nearest of 256.
[[ $COLORTERM == (truecolor|24bit) ||
   $TERM_PROGRAM == (Apple_Terminal|iTerm.app|ghostty|WezTerm|vscode|Hyper|Tabby|Jopayn) ||
   -n $KITTY_WINDOW_ID || -n $WT_SESSION || -n $ALACRITTY_WINDOW_ID ]] ||
  zmodload zsh/nearcolor 2>/dev/null

typeset -gA _glint=(
  fg '#e4e4e7' dim '#8b8d98' ghost '#5c5e6b' purple '#a78bfa' yellow '#e5c07b'
  green '#6fcf73' orange '#e8875a' red '#e5604f' blue '#6aa9f4' cyan '#5fc4c9'
  ${(kv)GLINTLINE_COLORS}   # a plain list or an associative array both work
)

: ${GLINTLINE_SYMBOL:='>'} ${GLINTLINE_DOT:='●'} ${GLINTLINE_DIR_DEPTH:=3}
: ${GLINTLINE_MIN_DURATION:=1} ${GLINTLINE_NEWLINE:=1} ${GLINTLINE_GIT:=1} ${GLINTLINE_HIGHLIGHT:=1}

typeset -g _glint_start _glint_line

_glint_preexec() { _glint_start=$EPOCHREALTIME }

_glint_git() {
  local line branch oid ahead=0 behind=0 changed=0 untracked=0 out
  local -a st
  st=("${(@f)$(git --no-optional-locks status --porcelain=v2 --branch 2>/dev/null)}")
  [[ -n $st[1] ]] || return
  for line in $st; do
    case $line in
      '# branch.oid '*)  oid=${line#\# branch.oid } ;;
      '# branch.head '*) branch=${line#\# branch.head } ;;
      '# branch.ab '*)   line=${line#\# branch.ab }; ahead=${${line%% *}#+}; behind=${${line##* }#-} ;;
      '? '*) (( untracked++ )) ;;
      '#'*) ;;
      *) (( changed++ )) ;;
    esac
  done
  [[ $branch == '(detached)' ]] && branch=${oid[1,7]}
  out=" %F{$_glint[dim]}on%f %B%F{$_glint[green]}${branch//\%/%%}%f%b"
  (( changed ))   && out+="%F{$_glint[orange]} ±$changed%f"
  (( untracked )) && out+="%F{$_glint[dim]} ?$untracked%f"
  (( ahead ))     && out+="%F{$_glint[blue]} ↑$ahead%f"
  (( behind ))    && out+="%F{$_glint[blue]} ↓$behind%f"
  print -rn -- $out
}

_glint_precmd() {
  local code=$? line dir=%~ dot=green
  (( GLINTLINE_DIR_DEPTH )) && dir="%${GLINTLINE_DIR_DEPTH}~"
  (( code )) && dot=red

  line="%F{$_glint[$dot]}$GLINTLINE_DOT%f "
  [[ -n $SSH_CONNECTION ]] && line+="%F{$_glint[cyan]}%n@%m%f "
  [[ -n $VIRTUAL_ENV ]] && line+="%F{$_glint[cyan]}(${VIRTUAL_ENV:t})%f "
  line+="%B%F{$_glint[yellow]}$dir%f%b"
  (( GLINTLINE_GIT )) && line+=$(_glint_git)

  if [[ -n $_glint_start ]]; then
    local secs=$(( EPOCHREALTIME - _glint_start )) took
    if (( secs >= 60 )); then
      local -i whole=secs
      took="$(( whole / 60 ))m$(( whole % 60 ))s"
    elif (( secs >= GLINTLINE_MIN_DURATION )); then
      printf -v took '%.1fs' $secs
    fi
    [[ -n $took ]] && line+="%F{$_glint[dim]} · $took%f"
    (( code )) && line+="%F{$_glint[dim]} (→ exit $code)%f"
  fi
  _glint_start=
  _glint_line=$line
  (( GLINTLINE_NEWLINE )) && print
}

add-zsh-hook preexec _glint_preexec
add-zsh-hook precmd _glint_precmd

PROMPT='${_glint_line}
%B%F{$_glint[purple]}${GLINTLINE_SYMBOL}%f%b '
PROMPT2='%F{$_glint[ghost]}·%f '
RPROMPT=
VIRTUAL_ENV_DISABLE_PROMPT=1

if (( GLINTLINE_HIGHLIGHT )); then
  # Works whether zsh-syntax-highlighting loads before or after the theme.
  typeset -gA ZSH_HIGHLIGHT_STYLES
  ZSH_HIGHLIGHT_STYLES+=(
    default                       "fg=$_glint[fg]"
    unknown-token                 "fg=$_glint[red]"
    reserved-word                 "fg=$_glint[purple]"
    alias                         "fg=$_glint[green],bold"
    suffix-alias                  "fg=$_glint[green],bold"
    global-alias                  "fg=$_glint[green]"
    builtin                       "fg=$_glint[green],bold"
    function                      "fg=$_glint[green],bold"
    command                       "fg=$_glint[green],bold"
    precommand                    "fg=$_glint[green],underline"
    hashed-command                "fg=$_glint[green]"
    arg0                          "fg=$_glint[green]"
    commandseparator              "fg=$_glint[dim]"
    path                          "fg=$_glint[fg],underline"
    path_prefix                   "fg=$_glint[fg],underline"
    globbing                      "fg=$_glint[blue]"
    history-expansion             "fg=$_glint[blue]"
    single-hyphen-option          "fg=$_glint[yellow]"
    double-hyphen-option          "fg=$_glint[yellow]"
    single-quoted-argument        "fg=$_glint[orange]"
    double-quoted-argument        "fg=$_glint[orange]"
    dollar-quoted-argument        "fg=$_glint[orange]"
    back-quoted-argument          "fg=$_glint[purple]"
    dollar-double-quoted-argument "fg=$_glint[cyan]"
    back-double-quoted-argument   "fg=$_glint[cyan]"
    back-dollar-quoted-argument   "fg=$_glint[cyan]"
    assign                        "fg=$_glint[fg]"
    redirection                   "fg=$_glint[purple]"
    comment                       "fg=$_glint[ghost],italic"
  )
  ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE="fg=$_glint[ghost]"
fi
