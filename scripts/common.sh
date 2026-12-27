# Common environment helpers for Valai World Labs CLI launchers (bin/).
# Supports macOS, Linux, and Windows (Git Bash).

case "$(uname -s 2>/dev/null || echo unknown)" in
  Darwin) VALAI_OS="${VALAI_OS:-mac}" ;;
  MINGW*|MSYS*|CYGWIN*) VALAI_OS="${VALAI_OS:-windows}" ;;
  *) VALAI_OS="${VALAI_OS:-linux}" ;;
esac
export VALAI_OS
export EDITLABS_OS="$VALAI_OS"

native_path() {
  if [ "$VALAI_OS" = windows ] && command -v cygpath >/dev/null 2>&1; then
    cygpath -m "$1"
  else
    printf '%s' "$1"
  fi
}
ROOT="$(native_path "$ROOT")"

export PYTHONUTF8=1 PYTHONIOENCODING=utf-8

if [ "$VALAI_OS" = windows ]; then
  SEP_PY=";"; VENV_BIN="Scripts"; PY_EXE="python.exe"
else
  SEP_PY=":"; VENV_BIN="bin"; PY_EXE="python"
fi

add_pythonpath() {
  local extra="$1"
  PYTHONPATH="$extra${PYTHONPATH:+$SEP_PY$PYTHONPATH}"
  export PYTHONPATH
}

# Persistent data outside plugin folder (survives updates)
if [ -n "${VALAI_LABS_DATA:-}" ]; then
  VALAI_LABS_DATA="$(native_path "$VALAI_LABS_DATA")"
else
  VALAI_LABS_DATA="$(native_path "$HOME")/.local/share/valai-world-labs"
fi
export VALAI_LABS_DATA
export EDITLABS_DATA="$VALAI_LABS_DATA"

# Valai World Brand & Meme Paths
export VALAI_BRAND_DIR="${VALAI_BRAND_DIR:-$ROOT/brand}"
export VALAI_MEMES_DIR="${VALAI_MEMES_DIR:-/Users/apple/Documents/Antigravity/memes}"
export VALAI_HISTORY_LOG="${VALAI_HISTORY_LOG:-$ROOT/history/episodes_log.json}"

# Skill Directories
CV_SKILL="$ROOT/skills/valai-shorts-cutter"
MV_SKILL="$ROOT/skills/valai-motion"
DI_SKILL="$ROOT/skills/valai-rough-cut"
ARCHIVE_SKILL="$ROOT/skills/valai-archive-doc"
EXPLAINER_SKILL="$ROOT/skills/valai-explainer"
XRAY_SKILL="$ROOT/skills/valai-xray-collage"
STORY_SKILL="$ROOT/skills/valai-story-collage"
CREW_SKILL="$ROOT/skills/valai-motion-crew"

# Isolated Python Virtualenvs
CV_PY="$VALAI_LABS_DATA/venv-shorts/$VENV_BIN/$PY_EXE"
MV_PY="$VALAI_LABS_DATA/venv-motion/$VENV_BIN/$PY_EXE"
CL_PY="$VALAI_LABS_DATA/venv-collage/$VENV_BIN/$PY_EXE"

# Backward-compatible env vars for embedded Python engines
export VALAI_LABS_MOTOR="${VALAI_LABS_MOTOR:-$ROOT/motor/colagem}"
export EDITLABS_MOTOR="$VALAI_LABS_MOTOR"
export EDITLABS_ASSETS="$VALAI_LABS_DATA/collage/assets"
export CV_YUNET="$CV_SKILL/models/face_detection_yunet_2023mar.onnx"
export EDITLABS_AGENTS="$ROOT/agents"
export VALAI_AGENTS="$ROOT/agents"
export MOTION_VOX="$VALAI_LABS_DATA/valai-motion"
export VALAI_MOTION_DATA="$MOTION_VOX"

any_python() {
  local c
  for c in "$CL_PY" "$CV_PY" "$MV_PY"; do
    [ -x "$c" ] && { printf '%s' "$c"; return 0; }
  done
  for c in python3 python; do
    if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys' >/dev/null 2>&1; then
      command -v "$c"; return 0
    fi
  done
  return 1
}

needs_setup() {
  echo "Valai World Labs Python environments are not initialized yet." >&2
  echo "Run:  $ROOT/bin/valai-setup   (creates venvs in $VALAI_LABS_DATA)" >&2
  exit 3
}
