#!/usr/bin/env python3
"""Python runner and input validator for prj-knowledge-transfer-bus-factor."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "448",
  "slug": "prj-knowledge-transfer-bus-factor",
  "title": "Eliminating Single-Point-of-Failure Knowledge Silos (Bus Factor)",
  "description": "Audits critical workflows for single-person dependencies (Bus Factor = 1) and executes structured knowledge-transfer, runbook, and shadowing plans to build operational resilience.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Critical Systems & Workflows",
      "detail": "List of core processes, deployments, credentials, and vendor contacts."
    },
    {
      "field": "Current Owner & Backup",
      "detail": "Who currently holds the knowledge and who is designated as the backup(s)."
    },
    {
      "field": "Transition Timeline",
      "detail": "Available weeks before leave, offboarding, or handover deadline."
    },
    {
      "field": "Documentation Repository",
      "detail": "Canonical wiki/repo location for runbooks and architecture diagrams."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Run a Bus-Factor Dependency Audit",
      "actions": [
        "List the team's top 15-25 critical workflows and score each by Bus Factor (number of people who can execute it solo today).",
        "Flag all Bus Factor = 1 items with High business impact for immediate remediation."
      ]
    },
    {
      "stepTitle": "Create Minimum Viable Runbooks and Access Maps",
      "actions": [
        "Document step-by-step runbooks for each flagged workflow: Purpose, Prerequisites/Access, Step-by-Step Execution, Verification, Rollback, and Escalation Contacts.",
        "Transfer credentials/admin roles into shared team vaults/groups rather than personal accounts."
      ]
    },
    {
      "stepTitle": "Execute 3-Stage Shadowing Protocol",
      "actions": [
        "Stage 1 (I Do, You Watch): expert runs the task while recording a short screen-share and narrating edge cases.",
        "Stage 2 (We Do Together): trainee drives using the runbook with expert coaching.",
        "Stage 3 (You Do, I Watch): trainee executes solo end-to-end and updates the runbook where any step was unclear."
      ]
    },
    {
      "stepTitle": "Validate Recovery and Edge-Case Readiness",
      "actions": [
        "Run a tabletop drill or test-environment failure simulation to confirm the backup can troubleshoot, not just follow happy-path steps.",
        "Verify all permissions, 2FA backups, and vendor portal logins actually work for the new owner."
      ]
    },
    {
      "stepTitle": "Schedule Quarterly Bus-Factor Rotation",
      "actions": [
        "Rotate primary execution of recurring ops tasks quarterly so backup knowledge stays fresh.",
        "Include Bus Factor >= 2 as a mandatory launch gate for new projects."
      ]
    }
  ],
  "rules": [
    "Bus Factor Target: 0 critical workflows at Bus Factor = 1; minimum Bus Factor >= 2 (Primary + Verified Backup).",
    "3-Stage Transfer Rule: knowledge transfer is incomplete until Stage 3 ('Trainee executes solo using runbook') passes.",
    "Credential Invariant: zero production/vendor secrets tied solely to an individual's personal email or hardware token."
  ],
  "pitfalls": [
    "Asking a departing employee to 'write a bunch of docs' in their final 3 days with no live shadowing or testing.",
    "Assuming a teammate knows how to run a process because they attended a 1-hour overview meeting.",
    "Forgetting hidden access dependencies (API keys, billing portals, 2FA devices) until the primary owner is unreachable."
  ],
  "checklist": [
    "Bus-Factor Audit Matrix (Workflow, Business Impact, Current Owners, Target Backup, Status).",
    "Tested Runbooks stored in canonical team wiki with verification/rollback steps.",
    "3-Stage Shadowing Sign-Off Log.",
    "Shared Access & Credential Transfer Checklist."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
