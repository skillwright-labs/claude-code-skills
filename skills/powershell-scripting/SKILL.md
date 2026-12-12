---
name: powershell-scripting
description: Write, explain and debug PowerShell scripts for Windows administration and cross-platform automation, covering Windows PowerShell 5.1 vs. PowerShell 7 differences, cmdlets and the object pipeline, filtering and formatting, variables, arrays and hashtables, functions with parameters and validation, error handling (try/catch, -ErrorAction, $ErrorActionPreference), working with files, CSV and JSON, the registry, services and processes, scheduled tasks, remoting, modules (Microsoft Graph, Az, ActiveDirectory), execution policy, safe -WhatIf/-Confirm practices, and testing with Pester. Use when someone needs a PowerShell command or script, is automating Windows or Microsoft 365 tasks, or has a PowerShell error.
---

# PowerShell Scripting

## 1. Context

Edition and version (`$PSVersionTable`: Windows PowerShell 5.1 ships with Windows; PowerShell 7 is cross-platform and newer), OS, admin rights, modules available, and whether it runs interactively or unattended (scheduled task, CI). Explain destructive commands and include `-WhatIf` first.

## 2. Pipeline thinking

PowerShell passes **objects**, not text: `Get-Process | Where-Object CPU -gt 100 | Sort-Object CPU -Descending | Select-Object -First 5 Name, Id, CPU`. Filter early (use `-Filter` parameters where cmdlets offer them, e.g. `Get-ChildItem -Filter *.log`), format last (`Format-Table` only for display; it breaks further processing). Discover with `Get-Command *service*`, `Get-Help Get-Service -Examples`, `Get-Member`.

## 3. Script template

```powershell
#Requires -Version 5.1
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)]
    [ValidateScript({ Test-Path $_ -PathType Container })]
    [string]$Path,

    [ValidateRange(1, 3650)]
    [int]$OlderThanDays = 30
)

$ErrorActionPreference = 'Stop'
$cutoff = (Get-Date).AddDays(-$OlderThanDays)

try {
    $files = Get-ChildItem -Path $Path -File -Recurse -ErrorAction SilentlyContinue |   # skip unreadable folders
        Where-Object LastWriteTime -lt $cutoff
    foreach ($file in $files) {
        if ($PSCmdlet.ShouldProcess($file.FullName, 'Remove')) {
            Remove-Item -LiteralPath $file.FullName -Confirm:$false   # ShouldProcess already asked
        }
    }
    Write-Verbose "Processed $($files.Count) files older than $cutoff"
}
catch {
    Write-Error "Cleanup failed: $($_.Exception.Message)" -ErrorAction Continue  # under 'Stop', Write-Error would throw
    exit 1
}
```
Run with `-WhatIf` to preview and `-Verbose` for detail. `SupportsShouldProcess` gives `-WhatIf`/`-Confirm` for free. Use `-LiteralPath` for paths with brackets.

## 4. Error handling

Many errors are non-terminating: `try/catch` only catches them with `-ErrorAction Stop` (per command) or `$ErrorActionPreference = 'Stop'`. Inspect `$_.Exception`, `$_.InvocationInfo`; `$LASTEXITCODE` for native executables (`if ($LASTEXITCODE -ne 0) { throw "..." }`).

## 5. Common tasks

- **Files/CSV/JSON**: `Import-Csv`/`Export-Csv -NoTypeInformation` (`-Encoding utf8` explicitly in 5.1), `Get-Content -Raw | ConvertFrom-Json`, `ConvertTo-Json -Depth 5` (default depth truncates nested objects).
- **Services/processes**: `Get-Service`, `Restart-Service -Name Spooler`, `Get-Process`, `Stop-Process -Id`.
- **Registry**: `Get-ItemProperty 'HKLM:\SOFTWARE\...'`, `Set-ItemProperty` (back up first).
- **Scheduled tasks** (from an elevated session): `$a = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -ExecutionPolicy Bypass -File "C:\Scripts\job.ps1"'` (`pwsh.exe` only if PowerShell 7 is installed), `$t = New-ScheduledTaskTrigger -Daily -At 2am`, `$p = New-ScheduledTaskPrincipal -UserId 'SYSTEM' -RunLevel Highest` (or a gMSA), `Register-ScheduledTask -TaskName 'Cleanup' -Action $a -Trigger $t -Principal $p`; run under a least-privileged account; log to a file.
- **Remoting**: `Invoke-Command -ComputerName srv1 -ScriptBlock { ... }` (WinRM), or SSH-based remoting in PowerShell 7.
- **Microsoft 365/Entra**: Microsoft Graph PowerShell SDK (`Connect-MgGraph -Scopes ...`, least-privilege scopes); the older AzureAD and MSOnline modules are retired. Exchange Online: `ExchangeOnlineManagement`. Azure: `Az` modules.

## 6. Gotchas

- 5.1 vs. 7: default encodings differ (5.1 writes UTF-16LE with `>`/Out-File, ANSI with Set-Content, ASCII with Export-Csv; `-Encoding utf8` in 5.1 adds a BOM), `&&`/`||`, ternary and `??` operators exist only in 7, some Windows-only modules need compatibility in 7.
- Comparison operators are `-eq`, `-ne`, `-gt`, `-like`, `-match` (case-insensitive by default; `-ceq` for case-sensitive); `$null` on the left (`$null -eq $x`).
- Arrays: `@()` to force an array, `+=` on arrays is slow in loops (use `[System.Collections.Generic.List[object]]` or collect loop output).
- Quoting: single quotes are literal, double quotes expand `$var` and `$(expr)`.
- Execution policy is not a security boundary; sign scripts in managed environments; prefer `-ExecutionPolicy Bypass` only for a specific trusted script invocation, not machine-wide changes.

## 7. Quality

`PSScriptAnalyzer` for linting, Pester tests (`Describe`/`It`/`Should`), comment-based help (`.SYNOPSIS`, `.EXAMPLE`), no hard-coded secrets (use `SecretManagement`, managed identities or credential prompts), logging with `Start-Transcript` or structured logs.

## Output

A script or one-liner for the stated PowerShell version with comments, parameters and `-WhatIf` support for changes, example invocations, expected output, and notes on required modules, permissions and 5.1/7 differences.
