# Privacy

Lucky Touch Input is local-only.

- No network requests, accounts, telemetry, advertising, or update checks.
- No typed keys, inserted text, prompt text, or clipboard contents are written to logs.
- Session snippets remain in memory and disappear when the process exits.
- The separate **编辑短语…** command creates a plain-text example only if
  `%LOCALAPPDATA%\LuckyDive\phrases.txt` is missing. It opens Notepad, not a cloud service.
  The file persists across sessions, is also readable by Dive, and is not encrypted.
  Keep secrets out of it. Without the file, the dock uses four built-in phrases.
- A phrase goes to the foreground app as literal text, without copying it to the clipboard or
  pressing Enter. That app's own privacy settings and behavior apply.
- Diagnostics contain only timestamps, operation names, exception types, and exception messages.
- Settings and diagnostics are stored under `%LOCALAPPDATA%\Lucky\TouchInput`.
