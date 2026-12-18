#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
