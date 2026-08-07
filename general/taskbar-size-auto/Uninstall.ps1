<#
.SYNOPSIS
    Removes the TaskbarSizeAuto scheduled task and stops the watcher.

.PARAMETER KeepFiles
    Leave %LOCALAPPDATA%\TaskbarSizeAuto (script + log) in place.

.PARAMETER TaskbarSize
    Taskbar size to leave behind: 'Default' (the Windows default) or 'Small'.
#>
[CmdletBinding()]
param(
    [switch]$KeepFiles,
    [ValidateSet('Default', 'Small')]
    [string]$TaskbarSize = 'Default'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$taskName   = 'TaskbarSizeAuto'
$installDir = Join-Path $env:LOCALAPPDATA 'TaskbarSizeAuto'
$scriptName = 'TaskbarSizeAuto.ps1'

if (Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue) {
    Stop-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
    Unregister-ScheduledTask -TaskName $taskName -Confirm:$false
    Write-Host "Removed scheduled task '$taskName'."
} else {
    Write-Host "Scheduled task '$taskName' was not registered."
}

Get-CimInstance Win32_Process -Filter "Name = 'powershell.exe' OR Name = 'pwsh.exe'" |
    Where-Object { $_.CommandLine -and $_.CommandLine -like "*$scriptName*" -and $_.ProcessId -ne $PID } |
    ForEach-Object {
        Write-Host "Stopping watcher (PID $($_.ProcessId))"
        Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue
    }

Add-Type -Namespace 'TaskbarSizeAutoUninstall' -Name 'Native' -MemberDefinition @'
[DllImport("user32.dll", CharSet = CharSet.Auto, SetLastError = true)]
private static extern IntPtr SendMessageTimeout(IntPtr hWnd, uint Msg, UIntPtr wParam, string lParam,
                                                uint fuFlags, uint uTimeout, out IntPtr lpdwResult);
public static void NotifyTraySettingsChanged()
{
    IntPtr result;
    SendMessageTimeout((IntPtr)0xFFFF, 0x001A, UIntPtr.Zero, "TraySettings", 0x0002, 3000, out result);
}
'@

$value = if ($TaskbarSize -eq 'Small') { 1 } else { 0 }
New-ItemProperty -LiteralPath 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced' `
    -Name 'TaskbarSize' -Value $value -PropertyType DWord -Force | Out-Null
[TaskbarSizeAutoUninstall.Native]::NotifyTraySettingsChanged()
Write-Host "Taskbar size left at '$TaskbarSize'."

if (-not $KeepFiles -and (Test-Path -LiteralPath $installDir)) {
    Remove-Item -LiteralPath $installDir -Recurse -Force
    Write-Host "Removed $installDir"
}
