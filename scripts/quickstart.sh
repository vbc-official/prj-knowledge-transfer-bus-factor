#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="448"
SKILL_SLUG="prj-knowledge-transfer-bus-factor"
REPO_URL="https://github.com/vbc-official/prj-knowledge-transfer-bus-factor.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Critical Systems & Workflows" "List of core processes, deployments, credentials, and vendor contacts."
  printf '  - %s: %s\n' "Current Owner & Backup" "Who currently holds the knowledge and who is designated as the backup(s)."
  printf '  - %s: %s\n' "Transition Timeline" "Available weeks before leave, offboarding, or handover deadline."
  printf '  - %s: %s\n' "Documentation Repository" "Canonical wiki/repo location for runbooks and architecture diagrams."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bus-Factor Audit Matrix (Workflow, Business Impact, Current Owners, Target Backup, Status)."
  printf '%s\n' "2. [ ] Tested Runbooks stored in canonical team wiki with verification/rollback steps."
  printf '%s\n' "3. [ ] 3-Stage Shadowing Sign-Off Log."
  printf '%s\n' "4. [ ] Shared Access & Credential Transfer Checklist."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
