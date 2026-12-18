<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-knowledge-transfer-bus-factor.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-knowledge-transfer-bus-factor'
)

$ErrorActionPreference = 'Stop'
$SkillId = '448'
$SkillSlug = 'prj-knowledge-transfer-bus-factor'
$RepoUrl = 'https://github.com/vbc-official/prj-knowledge-transfer-bus-factor.git'

$RequiredInputs = @(
    @{ Field = 'Critical Systems & Workflows'; Detail = 'List of core processes, deployments, credentials, and vendor contacts.' },
    @{ Field = 'Current Owner & Backup'; Detail = 'Who currently holds the knowledge and who is designated as the backup(s).' },
    @{ Field = 'Transition Timeline'; Detail = 'Available weeks before leave, offboarding, or handover deadline.' },
    @{ Field = 'Documentation Repository'; Detail = 'Canonical wiki/repo location for runbooks and architecture diagrams.' }
)
$Checklist = @(
    'Bus-Factor Audit Matrix (Workflow, Business Impact, Current Owners, Target Backup, Status).',
    'Tested Runbooks stored in canonical team wiki with verification/rollback steps.',
    '3-Stage Shadowing Sign-Off Log.',
    'Shared Access & Credential Transfer Checklist.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Eliminating Single-Point-of-Failure Knowledge Silos (Bus Factor)'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
