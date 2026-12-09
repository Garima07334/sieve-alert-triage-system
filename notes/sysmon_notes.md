event 1

Application: conhost.exe
Image: C:\Windows\System32\conhost.exe
CommandLine:\??\C:\WINDOWS\system32\conhost.exe 0xffffffff -ForceV1
ParentImage: wevtutil.exe
User:91904
Time:12:14:06



event 2

Application: chrome.exe
Image:C:\Users\91904\AppData\Local\Google\Chrome\Application\chrome.exe
CommandLine:"C:\Users\91904\AppData\Local\Google\Chrome\Application\chrome.exe" --
ParentImage:chrome.exe
User:91904
Time:12:13:29

✅ conhost.exe
→ legitimate tool + context matters

✅ chrome.exe
→ multi-process applications

✅ firefox.exe
→ parent-child relationship

✅ powershell.exe
→ suspicious only based on behavior

✅ powershell.exe with command
→ command-line analysis



........................................
# Current Sysmon Configuration

Hashing:
SHA256 enabled

Enabled:
- Process Creation (Event ID 1)

Disabled:
- Network Connection (Event ID 3)
- Image Loading (Event ID 7)

Observation:
Sysmon telemetry depends on configuration.
Without network monitoring, detection capability is limited.