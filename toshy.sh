#!/usr/bin/env bash
# Mac-style keyboard shortcuts on Linux desktops, via Toshy.
# Safe to re-run: installs Toshy if it is missing, then applies tool_config/toshy.
set -e

DOTFILES_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOSHY_SRC="$HOME/.local/src/toshy"
TOSHY_CONFIG="$HOME/.config/toshy/toshy_config.py"
VIRTUAL_DESKTOPS=4

if [[ "$(uname -s)" != "Linux" ]]; then
  echo "toshy: Linux only, skipping"
  exit 0
fi

if [[ -z "${WAYLAND_DISPLAY:-}${DISPLAY:-}" ]]; then
  echo "toshy: no desktop session; run 'bash toshy.sh' from a terminal on the desktop"
  exit 0
fi

# ── Install ───────────────────────────────────────────────────────────────────

if [[ ! -f "$TOSHY_CONFIG" ]]; then
  if [[ ! -t 0 ]]; then
    echo "toshy: the installer asks questions; run 'bash toshy.sh' from a terminal"
    exit 0
  fi
  if [[ ! -d "$TOSHY_SRC/.git" ]]; then
    mkdir -p "$(dirname "$TOSHY_SRC")"
    git clone --depth=1 https://github.com/RedBearAK/toshy.git "$TOSHY_SRC"
  fi
  echo "toshy: answer 'y' when asked if the system was updated recently (Enter means no, and quits)"
  (cd "$TOSHY_SRC" && ./setup_toshy.py install)
  echo "toshy: reboot to finish the install"
fi

# ── Shortcuts ─────────────────────────────────────────────────────────────────

python3 "$DOTFILES_DIR/tool_config/toshy/apply.py"

if systemctl --user is-active --quiet toshy-config 2>/dev/null; then
  systemctl --user restart toshy-config
fi

# ── KDE: virtual desktops (like Mac Spaces) ───────────────────────────────────

if [[ "${XDG_CURRENT_DESKTOP:-}" == *KDE* ]] && command -v busctl >/dev/null 2>&1; then
  KWIN=(org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager)
  count="$(busctl --user get-property "${KWIN[@]}" count 2>/dev/null | awk '{print $2}')" || true
  if [[ "$count" =~ ^[0-9]+$ ]]; then
    for ((i = count; i < VIRTUAL_DESKTOPS; i++)); do
      busctl --user call "${KWIN[@]}" createDesktop us "$i" "Desktop $((i + 1))"
    done
  fi
fi
