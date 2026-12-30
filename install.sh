#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="dnd-battlemap-architect"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_SRC="${SCRIPT_DIR}/skills/${SKILL_NAME}"

TARGET="agents"
SCOPE="user"

usage() {
  cat <<EOF
Usage: bash install.sh [--target <target>] [--scope <user|project>]

Targets:
  antigravity   Install as a full native Antigravity plugin (~/.gemini/config/plugins/${SKILL_NAME})
  claude        Install skill for Claude Code (~/.claude/skills/${SKILL_NAME} or ./.claude/skills/${SKILL_NAME})
  agents        Install skill to cross-runtime standard dir (~/.agents/skills/${SKILL_NAME} or ./.agents/skills/${SKILL_NAME})
  codex         Install skill for Codex (~/.codex/skills/${SKILL_NAME} or ./.codex/skills/${SKILL_NAME})
  gemini        Install skill for Gemini CLI (~/.gemini/skills/${SKILL_NAME} or ./.gemini/skills/${SKILL_NAME})
  cursor        Install skill for Cursor (~/.cursor/skills/${SKILL_NAME} or ./.cursor/skills/${SKILL_NAME})
  all           Install to antigravity + claude + agents (user scope)

Options:
  --target      Target runtime (default: agents)
  --scope       user (global) or project (current directory) (default: user)
  -h, --help    Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --scope)
      SCOPE="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if [[ ! -f "${SKILL_SRC}/SKILL.md" ]]; then
  echo "Error: ${SKILL_SRC}/SKILL.md not found. Run this script from the repository root." >&2
  exit 1
fi

install_skill_dir() {
  local dest="$1"
  mkdir -p "$(dirname "${dest}")"
  rm -rf "${dest}"
  cp -R "${SKILL_SRC}" "${dest}"
  echo "Installed skill -> ${dest}"
}

install_antigravity_plugin() {
  local base_dir
  if [[ "${SCOPE}" == "project" ]]; then
    base_dir="${PWD}/.agents/plugins/${SKILL_NAME}"
  else
    base_dir="${HOME}/.gemini/config/plugins/${SKILL_NAME}"
  fi
  mkdir -p "${base_dir}/skills"
  cp "${SCRIPT_DIR}/plugin.json" "${base_dir}/plugin.json"
  cp "${SCRIPT_DIR}/README.md" "${base_dir}/README.md"
  rm -rf "${base_dir}/skills/${SKILL_NAME}"
  cp -R "${SKILL_SRC}" "${base_dir}/skills/${SKILL_NAME}"
  echo "Installed Antigravity plugin -> ${base_dir}"
}

resolve_base() {
  if [[ "${SCOPE}" == "project" ]]; then
    echo "${PWD}"
  else
    echo "${HOME}"
  fi
}

BASE="$(resolve_base)"

case "${TARGET}" in
  antigravity)
    install_antigravity_plugin
    ;;
  claude)
    install_skill_dir "${BASE}/.claude/skills/${SKILL_NAME}"
    ;;
  agents)
    install_skill_dir "${BASE}/.agents/skills/${SKILL_NAME}"
    ;;
  codex)
    install_skill_dir "${BASE}/.codex/skills/${SKILL_NAME}"
    ;;
  gemini)
    install_skill_dir "${BASE}/.gemini/skills/${SKILL_NAME}"
    ;;
  cursor)
    install_skill_dir "${BASE}/.cursor/skills/${SKILL_NAME}"
    ;;
  all)
    install_antigravity_plugin
    install_skill_dir "${BASE}/.claude/skills/${SKILL_NAME}"
    install_skill_dir "${BASE}/.agents/skills/${SKILL_NAME}"
    ;;
  *)
    echo "Unknown target: ${TARGET}" >&2
    usage
    exit 1
    ;;
esac

echo "Done! Restart or start a new agent turn to use '${SKILL_NAME}'."
