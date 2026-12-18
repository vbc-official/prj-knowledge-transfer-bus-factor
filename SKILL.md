---
name: prj-knowledge-transfer-bus-factor
description: >-
  Use when: A key engineer, ops specialist, or account lead is going on extended leave, rotating teams, or departing. Audits critical workflows for single-person dependencies (Bus Factor = 1) and executes structured knowledge-transfer, runbook, and shadowing plans to build operational resilience. Produces: Bus-Factor Audit Matrix (Workflow, Business Impact, Current Owners, Target Backup, Status). | Kích hoạt khi cần: Xóa bỏ điểm nghẽn tri thức đơn lẻ và rủi ro Bus Factor - Kiểm toán các quy trình trọng yếu phụ thuộc một cá nhân (Bus Factor = 1) và triển khai kế hoạch chuyển giao tri thức, runbook và kèm cặp để tăng sức bền vận hành..
---

# Eliminating Single-Point-of-Failure Knowledge Silos (Bus Factor) (Xóa bỏ điểm nghẽn tri thức đơn lẻ và rủi ro Bus Factor)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-knowledge-transfer-bus-factor`
> **VI Summary:** Kiểm toán các quy trình trọng yếu phụ thuộc một cá nhân (Bus Factor = 1) và triển khai kế hoạch chuyển giao tri thức, runbook và kèm cặp để tăng sức bền vận hành.

## 1. When to Use / Khi nào kích hoạt
- A key engineer, ops specialist, or account lead is going on extended leave, rotating teams, or departing.
- Only one person knows how to deploy a critical service, run payroll, or manage a key vendor integration.
- Building operational resilience before scaling or handing a live system to a support/ops team.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Bus Factor >= 2: every critical system, vendor relationship, and recurring operational task must have at least two capable operators.
- Documentation alone is not knowledge transfer: pair written runbooks with live shadowing and reverse-shadowing.
- Verify transfer by having the trainee execute the workflow solo while the expert only observes.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Critical Systems & Workflows** | List of core processes, deployments, credentials, and vendor contacts. |
| **Current Owner & Backup** | Who currently holds the knowledge and who is designated as the backup(s). |
| **Transition Timeline** | Available weeks before leave, offboarding, or handover deadline. |
| **Documentation Repository** | Canonical wiki/repo location for runbooks and architecture diagrams. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Run a Bus-Factor Dependency Audit
  - List the team's top 15-25 critical workflows and score each by Bus Factor (number of people who can execute it solo today).
  - Flag all Bus Factor = 1 items with High business impact for immediate remediation.

### Step 2: Create Minimum Viable Runbooks and Access Maps
  - Document step-by-step runbooks for each flagged workflow: Purpose, Prerequisites/Access, Step-by-Step Execution, Verification, Rollback, and Escalation Contacts.
  - Transfer credentials/admin roles into shared team vaults/groups rather than personal accounts.

### Step 3: Execute 3-Stage Shadowing Protocol
  - Stage 1 (I Do, You Watch): expert runs the task while recording a short screen-share and narrating edge cases.
  - Stage 2 (We Do Together): trainee drives using the runbook with expert coaching.
  - Stage 3 (You Do, I Watch): trainee executes solo end-to-end and updates the runbook where any step was unclear.

### Step 4: Validate Recovery and Edge-Case Readiness
  - Run a tabletop drill or test-environment failure simulation to confirm the backup can troubleshoot, not just follow happy-path steps.
  - Verify all permissions, 2FA backups, and vendor portal logins actually work for the new owner.

### Step 5: Schedule Quarterly Bus-Factor Rotation
  - Rotate primary execution of recurring ops tasks quarterly so backup knowledge stays fresh.
  - Include Bus Factor >= 2 as a mandatory launch gate for new projects.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Bus Factor Target: 0 critical workflows at Bus Factor = 1; minimum Bus Factor >= 2 (Primary + Verified Backup).
- 3-Stage Transfer Rule: knowledge transfer is incomplete until Stage 3 ('Trainee executes solo using runbook') passes.
- Credential Invariant: zero production/vendor secrets tied solely to an individual's personal email or hardware token.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Asking a departing employee to 'write a bunch of docs' in their final 3 days with no live shadowing or testing.
- [!] Assuming a teammate knows how to run a process because they attended a 1-hour overview meeting.
- [!] Forgetting hidden access dependencies (API keys, billing portals, 2FA devices) until the primary owner is unreachable.

### Verification Checklist
- [ ] Bus-Factor Audit Matrix (Workflow, Business Impact, Current Owners, Target Backup, Status).
- [ ] Tested Runbooks stored in canonical team wiki with verification/rollback steps.
- [ ] 3-Stage Shadowing Sign-Off Log.
- [ ] Shared Access & Credential Transfer Checklist.
