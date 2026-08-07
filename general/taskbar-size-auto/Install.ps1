<#
.SYNOPSIS
    Installs the TaskbarSizeAuto watcher as a per-user scheduled task that starts at logon.

.DESCRIPTION
    Copies TaskbarSizeAuto.ps1 to %LOCALAPPDATA%\TaskbarSizeAuto, registers a scheduled task that
    launches it at logon, and starts it immediately. No administrator rights are required: the task
    runs as the current user and only writes to HKCU.

.PARAMETER PollSeconds
    Safety-net re-check interval passed through to the watcher.
#>
[CmdletBinding()]
param(
    [ValidateRange(5, 3600)]
    [int]$PollSeconds = 20
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$taskName   = 'TaskbarSizeAuto'
$installDir = Join-Path $env:LOCALAPPDATA 'TaskbarSizeAuto'
$scriptName = 'TaskbarSizeAuto.ps1'
$source     = Join-Path $PSScriptRoot $scriptName
$target     = Join-Path $installDir $scriptName

if (-not (Test-Path -LiteralPath $source)) {
    throw "Cannot find $scriptName next to this installer (expected at $source)."
}

New-Item -ItemType Directory -Path $installDir -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Force
Write-Host "Installed watcher to $target"

# Stop anything already running so the new copy takes over.
Get-CimInstance Win32_Process -Filter "Name = 'powershell.exe' OR Name = 'pwsh.exe'" |
    Where-Object { $_.CommandLine -and $_.CommandLine -like "*$scriptName*" -and $_.ProcessId -ne $PID } |
    ForEach-Object {
        Write-Host "Stopping existing watcher (PID $($_.ProcessId))"
        Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue
    }

# Windows PowerShell 5.1 is used deliberately: Microsoft.Win32.SystemEvents ships in-box there.
$psExe    = Join-Path $env:WINDIR 'System32\WindowsPowerShell\v1.0\powershell.exe'
$taskArgs = '-NoProfile -NonInteractive -ExecutionPolicy Bypass -WindowStyle Hidden ' +
            "-File `"$target`" -PollSeconds $PollSeconds"

$userId    = "$env:USERDOMAIN\$env:USERNAME"
$action    = New-ScheduledTaskAction -Execute $psExe -Argument $taskArgs
$trigger   = New-ScheduledTaskTrigger -AtLogOn -User $userId
$principal = New-ScheduledTaskPrincipal -UserId $userId -LogonType Interactive -RunLevel Limited
$settings  = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -DontStopOnIdleEnd `
    -StartWhenAvailable `
    -Hidden `
    -MultipleInstances IgnoreNew `
    -ExecutionTimeLimit ([TimeSpan]::Zero) `
    -RestartCount 3 `
    -RestartInterval (New-TimeSpan -Minutes 1)

Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger `
    -Principal $principal -Settings $settings -Description 'Sets the taskbar size based on connected monitors.' -Force | Out-Null
Write-Host "Registered scheduled task '$taskName' (starts at logon)."

Start-ScheduledTask -TaskName $taskName
Start-Sleep -Seconds 3

$running = @(Get-CimInstance Win32_Process -Filter "Name = 'powershell.exe'" |
    Where-Object { $_.CommandLine -and $_.CommandLine -like "*$scriptName*" })

if ($running.Count -gt 0) {
    Write-Host "Watcher is running (PID $($running[0].ProcessId))." -ForegroundColor Green
} else {
    Write-Warning "Watcher does not appear to be running. Check $installDir\TaskbarSizeAuto.log"
}

Write-Host "Log file: $installDir\TaskbarSizeAuto.log"
