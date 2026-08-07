<#
.SYNOPSIS
    Switches the Windows 11 taskbar size automatically based on the monitors in use.

.DESCRIPTION
    At least one external monitor active -> Taskbar size = "Default"
    Internal laptop panel only           -> Taskbar size = "Small"

    The Windows 11 "Settings > Personalization > Taskbar > Taskbar size" control is backed by
    the DWORD  HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced\TaskbarSize
    (0 = Default, 1 = Small). Explorer applies the value live once it receives a
    WM_SETTINGCHANGE broadcast with the "TraySettings" tag, so no Explorer restart is needed.

    Monitors are classified through WMI (WmiMonitorConnectionParams.VideoOutputTechnology), which
    only reports *active* displays. That makes docked-with-the-lid-closed behave correctly: the
    internal panel is inactive and the external monitor is, so the taskbar stays "Default".

.PARAMETER Once
    Evaluate and apply a single time, then exit. Used by Install.ps1 and for manual testing.

.PARAMETER Force
    Write the registry value and notify Explorer even when it already holds the target value.

.PARAMETER PollSeconds
    Safety-net re-check interval. The script is event driven; this only covers display changes
    that never raise a DisplaySettingsChanged event.
#>
[CmdletBinding()]
param(
    [switch]$Once,
    [switch]$Force,
    [ValidateRange(5, 3600)]
    [int]$PollSeconds = 20
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$script:RegPath     = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced'
$script:RegName     = 'TaskbarSize'
$script:SizeDefault = 0
$script:SizeSmall   = 1
$script:LogDir      = Join-Path $env:LOCALAPPDATA 'TaskbarSizeAuto'
$script:LogPath     = Join-Path $script:LogDir 'TaskbarSizeAuto.log'
$script:SourceId    = 'TaskbarSizeAuto.DisplaySettingsChanged'

# VideoOutputTechnology values that identify a built-in panel rather than an external monitor.
# 0x80000000 = INTERNAL, 6 = LVDS, 11 = DISPLAYPORT_EMBEDDED, 13 = UDI_EMBEDDED
$script:InternalTech = @([int64]2147483648, [int64]6, [int64]11, [int64]13)

function Write-Log {
    param([string]$Message)

    $line = '{0} [{1}] {2}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $PID, $Message
    Write-Verbose $line
    try {
        if (-not (Test-Path -LiteralPath $script:LogDir)) {
            New-Item -ItemType Directory -Path $script:LogDir -Force | Out-Null
        }
        if ((Test-Path -LiteralPath $script:LogPath) -and
            ((Get-Item -LiteralPath $script:LogPath).Length -gt 256KB)) {
            Move-Item -LiteralPath $script:LogPath -Destination "$script:LogPath.old" -Force
        }
        Add-Content -LiteralPath $script:LogPath -Value $line -Encoding UTF8
    } catch {
        # Logging must never take the watcher down.
    }
}

if (-not ('TaskbarSizeAuto.Native' -as [type])) {
    Add-Type -Namespace 'TaskbarSizeAuto' -Name 'Native' -MemberDefinition @'
[DllImport("user32.dll", CharSet = CharSet.Auto, SetLastError = true)]
private static extern IntPtr SendMessageTimeout(IntPtr hWnd, uint Msg, UIntPtr wParam, string lParam,
                                                uint fuFlags, uint uTimeout, out IntPtr lpdwResult);

// Tells Explorer to re-read taskbar settings without restarting it.
public static void NotifyTraySettingsChanged()
{
    IntPtr result;
    SendMessageTimeout((IntPtr)0xFFFF, 0x001A, UIntPtr.Zero, "TraySettings", 0x0002, 3000, out result);
}
'@
}

function Get-DisplayState {
    try {
        $params = @(Get-CimInstance -Namespace 'root\wmi' -ClassName 'WmiMonitorConnectionParams' -ErrorAction Stop)
        if ($params.Count -gt 0) {
            $external = @(
                $params | Where-Object { $script:InternalTech -notcontains [int64]$_.VideoOutputTechnology }
            ).Count
            return [pscustomobject]@{ External = $external; Total = $params.Count; Source = 'WMI' }
        }
        Write-Log 'WMI returned no monitors; falling back to active-screen count.'
    } catch {
        Write-Log "WMI monitor query failed ($($_.Exception.Message)); falling back to active-screen count."
    }

    Add-Type -AssemblyName System.Windows.Forms
    $total = @([System.Windows.Forms.Screen]::AllScreens).Count
    return [pscustomobject]@{ External = [Math]::Max(0, $total - 1); Total = $total; Source = 'Screen' }
}

function Get-CurrentTaskbarSize {
    try {
        return [int](Get-ItemProperty -LiteralPath $script:RegPath -Name $script:RegName -ErrorAction Stop).$($script:RegName)
    } catch {
        return $null
    }
}

function Update-TaskbarSize {
    param([switch]$Force)

    $state   = Get-DisplayState
    $target  = if ($state.External -ge 1) { $script:SizeDefault } else { $script:SizeSmall }
    $name    = if ($target -eq $script:SizeSmall) { 'Small' } else { 'Default' }
    $current = Get-CurrentTaskbarSize

    if (-not $Force -and $null -ne $current -and $current -eq $target) {
        Write-Verbose "No change needed (external=$($state.External), taskbar already $name)."
        return
    }

    New-ItemProperty -LiteralPath $script:RegPath -Name $script:RegName `
        -Value $target -PropertyType DWord -Force | Out-Null
    [TaskbarSizeAuto.Native]::NotifyTraySettingsChanged()

    Write-Log ('Monitors: {0} total / {1} external (via {2}) -> taskbar size = {3}.' -f `
        $state.Total, $state.External, $state.Source, $name)
}

Write-Log "Starting (Once=$($Once.IsPresent), Force=$($Force.IsPresent), PollSeconds=$PollSeconds)."
Update-TaskbarSize -Force:$Force

if ($Once) {
    Write-Log 'Ran in -Once mode; exiting.'
    return
}

Get-EventSubscriber -SourceIdentifier $script:SourceId -ErrorAction SilentlyContinue | Unregister-Event -Force

$eventsWired = $false
try {
    $null = Register-ObjectEvent -InputObject ([Microsoft.Win32.SystemEvents]) `
        -EventName 'DisplaySettingsChanged' -SourceIdentifier $script:SourceId
    $eventsWired = $true
    Write-Log 'Subscribed to DisplaySettingsChanged.'
} catch {
    Write-Log "Could not subscribe to DisplaySettingsChanged ($($_.Exception.Message)); relying on the ${PollSeconds}s poll."
}

try {
    while ($true) {
        if ($eventsWired) {
            $evt = Wait-Event -SourceIdentifier $script:SourceId -Timeout $PollSeconds
            if ($evt) {
                # Docking raises a burst of events; let the topology settle, then drain the queue.
                Start-Sleep -Milliseconds 1500
                Get-Event -SourceIdentifier $script:SourceId -ErrorAction SilentlyContinue | Remove-Event
            }
        } else {
            Start-Sleep -Seconds $PollSeconds
        }

        try {
            Update-TaskbarSize
        } catch {
            Write-Log "Update failed: $($_.Exception.Message)"
        }
    }
} finally {
    Get-EventSubscriber -SourceIdentifier $script:SourceId -ErrorAction SilentlyContinue | Unregister-Event -Force
    Write-Log 'Stopped.'
}
