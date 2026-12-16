# Using Touch

[Back to LuckyDive · Touch](../README.md) · [简体中文](TOUCH.zh-CN.md) · [Foldable remote session](FOLDABLE-UU.md#english)

Run `LuckyTouchInput.exe` on the **Windows host**, not the phone. Tap the destination field first.
Choose **短语** (phrases) for a repeat request or **键盘** (keyboard) to make edits and press key combinations.
A Windows tablet works directly. Touch requires neither DSH, an account, nor administrator rights.

## Keep the keyboard out of the way

- **Startup**: right-click the tray icon → 启动时 → 显示轻条 (dock, default), 仅驻留托盘 (tray only) or 展开键盘 (keyboard). This is separate from starting at Windows sign-in under 设置 → 启动.
- **Minimize**: tap `—` once to return to the dock. Tap 隐藏 to park in the tray. Choose 轻条靠左 from the tray to use the left edge.
- **Return**: click the parked tray icon for the dock. Double-click it or relaunch the EXE for the full keyboard. Tap `×` or 退出 to exit.
- **Windows**: a fresh install floats over the desktop. Upgrades keep your saved targeting mode. If the keyboard covers your editor, try pinning the editor.

## Three kinds of reusable text

- **短语 / Phrases** on the dock insert at the current cursor. The tray's 编辑短语… opens `%LOCALAPPDATA%\LuckyDive\phrases.txt` in Notepad. Reopen the row to reload. Dive can read the same file.
- **变量 / Session snippets** on the full keyboard hold clipboard text until you exit.
- **提示 / Built-in prompts** are on the full keyboard. In Phone and Everyday layouts, find both prompts and snippets in 工具 (Tools).

A phrase never presses Enter. If you change windows, refocus the destination and reselect the phrase. Review the draft in the receiving app before you send it.

## Modes

- **Follow foreground**: target and resize the current ordinary foreground window.
- **Pinned application**: keep targeting the process that was active when the mode was selected.
- **Floating** (fresh installs): keep the keyboard visible without resizing the target.

Settings are written to `%LOCALAPPDATA%\Lucky\TouchInput\settings.ini`. Enter keeps the keyboard
open by default. Windows touch-keyboard suppression is off by default.

## Everyday layout and Windows-keyboard handoff

Cycle **Settings → Layout** (`设置 → 布局`) through:

| Preset | Intended use and initial height |
| --- | --- |
| Standard | Existing controls; 42% in follow/pinned, 34% in floating mode |
| Phone large keys | Five-button bottom row and wide, rightmost Enter; 48% (floating cap: 44%) |
| Everyday | Desktop-style staggered rows, Tab, Ctrl, left/right arrows; 44% |

Height stays adjustable; selecting a preset applies its default height. Legacy `LargeKeys` settings
migrate without forcing existing users into a new layout. These presets do not change Windows DPI
or resolution: a host streaming 4K cannot infer the phone's physical dimensions.

![Everyday layout: actual WinForms control rendering at 1280 pixels wide](../assets/lucky-touch-input-everyday.png)

Ctrl and Shift
are one-shot: select a modifier, then a key, or tap the modifier again to cancel. Examples include
Ctrl+A, Shift+Tab, and Shift+arrow. **Tools → Edit** (`工具 → 编辑`) adds select-all, copy, paste, cut,
undo, redo, Home/End, and up/down arrows. Tools also retains scrolling and candidate paging.
The collapse-on-Enter setting affects bare Enter only, not Shift/Ctrl+Enter.

Change the native keyboard policy from Settings or the tray menu:

| Situation | Behavior |
| --- | --- |
| Yield (`让位`, default) | Hide Lucky and restore the target while a Windows keyboard is detected on its monitor; do not change Windows keyboard preferences |
| Mutual exclusion (`互斥`, experimental) | Temporarily suppress the touch keyboard only while Lucky is expanded with a valid target; release on collapse, target loss, or exit |
| Accessibility On-Screen Keyboard / OSK | Always yield; never close OSK, change its startup, or stop Windows input services |

Lucky resumes when the Windows keyboard disappears and the target is valid. Failed takeover waits
for native dismissal instead of repeatedly fighting the same pane; tray/EXE reopening permits an
explicit retry. Lease restoration preserves detected external preference changes; a forced kill
leaves a lease for next-launch recovery.

Modern touch panes require both window and input-pane geometry confirmation. A `TextInputHost`
process alone is not enough to hide candidates, emoji, or voice UI. Automatic exclusion may be
unavailable when Windows does not report a valid pane location. Use Windows touch-keyboard settings
or yielding in that case, not service shutdown. See Microsoft's explanation of the separate
[accessibility OSK](https://support.microsoft.com/en-us/accessibility/windows/use-the-on-screen-keyboard-osk-to-type).
UAC, elevated input, and transient flashes over a real UU connection still require explicit testing.

## Update, migrate, remove

- Exit before extracting an update into the same directory. Settings survive. If the directory
  changes, toggle startup off and on again to update the registered path.
- On first run, existing `LuckyTouchKeyboard` prototype settings are imported only if the new profile
  does not exist. Heights, Enter policy, and suppression choice are kept; the original is not modified.
  Codex maps to pinned application, Remote to follow foreground, and Desktop to floating.
- Exit the prototype and disable its login entry before upgrading. The app does not terminate other
  keyboards or rewrite their launch scripts.
- To remove: turn startup off, exit, and delete the extracted folder. Optionally remove the settings
  directory above. After a forced exit during suppression, restart once and exit normally first.

The shared phrase file is kept separately. Leave it in place if Dive still uses it.

## Troubleshooting

- Missing numbers: settings/snippets/prompts temporarily use the number row. Tap the active button,
  now labeled `数字`, to bring it back.
- Candidate paging: the buttons send Page Up / Page Down; the IME determines whether these page candidates.
- Native keyboard appearing: experimental suppression handles the touch keyboard, not the separate
  accessibility On-Screen Keyboard (`osk.exe`). It never disables Windows input services or kills OSK.
  Lucky yields to detected OSK. After target loss it releases suppression and remains in
  the tray without occupying the screen.
- Unsuitable window resizing: use Floating for apps with restrictive minimum sizes, games, or dialogs.
- Microsoft Pinyin: the shortcut refuses to overwrite an existing custom double-pinyin mapping.

## Important boundaries

- The active Windows IME owns text composition and candidates. Candidate buttons emit Page Up and
  Page Down, which can be remapped by an IME.
- `SendInput` is restricted by Windows integrity levels. Elevated targets and the UAC secure desktop
  are unsupported.
- Native keyboard suppression uses Windows per-user input settings and an input-pane observer. It is
  marked experimental and should be enabled only when the standard keyboard conflicts with the app.
- The current interface is in Simplified Chinese.

See [architecture](ARCHITECTURE.md), [privacy](PRIVACY.md),
[security](../SECURITY.md), [runtime notices](THIRD-PARTY.md), and [contributing](../CONTRIBUTING.md).

## Build and run

Install the .NET 10 SDK, then:

```powershell
dotnet build LuckyTouchInput.sln -c Release
dotnet run --project tests/LuckyTouchInput.Tests -c Release
dotnet run --project src/LuckyTouchInput/LuckyTouchInput.csproj -c Release
```

In a disposable interactive Windows account or VM with no existing keyboard profile,
`pwsh -File tests/Invoke-UiAcceptance.ps1` checks actual text, modes, Enter policies, settings,
scrolling, single-instance recovery, and registry round trips. It refuses existing settings.
Do not run the full UI acceptance on your everyday work desktop.

Create a portable x64 build:

```powershell
pwsh -File scripts/Publish.ps1
```

[Validation scope](VALIDATION.md)
