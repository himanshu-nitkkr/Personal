# TaskbarSizeAuto

Automatically switches the Windows 11 **taskbar size** based on the monitors you're using.

| Situation | Taskbar size |
| --- | --- |
| One or more external monitors active | **Default** |
| Internal laptop panel only | **Small** |

## How it works

Windows 11 25H2 (build 26200) added *Settings → Personalization → Taskbar → Taskbar size*. That
control is backed by a single registry value:

```
HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced
    TaskbarSize  (REG_DWORD)   0 = Default,  1 = Small
```

> Note: this is **not** the old `TaskbarSi` value from Windows 11 21H2/22H2. That one is ignored on
> current builds.

Explorer picks the value up live once it receives a `WM_SETTINGCHANGE` broadcast tagged
`TraySettings`, so **no Explorer restart and no sign-out is required** — the taskbar resizes within
about a second.

`TaskbarSizeAuto.ps1` runs as a small background process that:

1. Subscribes to `Microsoft.Win32.SystemEvents.DisplaySettingsChanged`, which fires on dock/undock,
   monitor hotplug, resolution changes and projection-mode changes.
2. Debounces the burst of events a dock produces (1.5 s settle), then classifies the active
   displays via WMI `WmiMonitorConnectionParams.VideoOutputTechnology`.
   `0x80000000` (INTERNAL), `6` (LVDS), `11` (DP embedded) and `13` (UDI embedded) count as the
   built-in panel; anything else is an external monitor.
3. Writes `TaskbarSize` only when it actually needs to change, then broadcasts `TraySettings`.
4. Re-checks every 20 s as a safety net in case an event is ever missed.

Because WMI only reports **active** displays, docking with the lid closed is handled correctly: the
internal panel is inactive and the external monitor is, so the taskbar stays **Default**.

## Install

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install.ps1
```

This copies the watcher to `%LOCALAPPDATA%\TaskbarSizeAuto`, registers a scheduled task that starts
it at logon, and starts it immediately. **No administrator rights needed** — it runs as you and only
writes to `HKCU`.

Optional: `-PollSeconds 30` to change the safety-net interval.

## Uninstall

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Uninstall.ps1
```

Removes the scheduled task, stops the watcher, deletes `%LOCALAPPDATA%\TaskbarSizeAuto` and leaves
the taskbar at **Default**. Use `-TaskbarSize Small` to leave it small instead, or `-KeepFiles` to
keep the script and log.

## Troubleshooting

Log file: `%LOCALAPPDATA%\TaskbarSizeAuto\TaskbarSizeAuto.log` (rotates at 256 KB)

```powershell
Get-Content "$env:LOCALAPPDATA\TaskbarSizeAuto\TaskbarSizeAuto.log" -Tail 20 -Wait
```

Check the task and the current state:

```powershell
Get-ScheduledTask -TaskName TaskbarSizeAuto | Select-Object TaskName, State
(Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced').TaskbarSize
```

Apply once without installing anything (useful for testing):

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\TaskbarSizeAuto.ps1 -Once -Force -Verbose
```

Confirm what Windows thinks is plugged in:

```powershell
Get-CimInstance -Namespace root\wmi -ClassName WmiMonitorConnectionParams |
    Select-Object InstanceName, VideoOutputTechnology
```

## Notes

- Changing the taskbar size manually in Settings works, but the watcher will re-assert its choice on
  the next display change (or within 20 s if it disagrees). Uninstall if you want manual control.
- The task deliberately runs under Windows PowerShell 5.1, where `Microsoft.Win32.SystemEvents`
  ships in-box; PowerShell 7 needs an extra NuGet package for it.
- Requires a Windows build that exposes the Taskbar size setting (Windows 11 25H2 / build 26200 or
  later). On older builds the `TaskbarSize` value is simply ignored.
