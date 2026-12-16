# LuckyDive

> **How can we make it easier and more natural for people to communicate with AI agents in different situations?**
>
> 在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？

When you control a PC from your phone, a few taps may be easiest. At your desk, it may be quicker to say what you need. That question connects our original touch keyboard to LuckyDive’s voice input today.

**Speak a draft. Send it when it sounds right.** LuckyDive adds local Mandarin dictation and a handful of Windows actions to [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) Desktop.

[简体中文](README.zh-CN.md) · [Download the DSH plugin](https://github.com/fofc12/luckydive/releases/tag/v0.2.0-alpha.1) · [Original touch keyboard](#from-the-archive--lucky-touch-input)

## Your first note

In DSH standard mode, click the microphone and say:

> 帮我记一张便签：明天下午三点，讨论项目计划。
>
> *Make a note: discuss the project plan tomorrow at 3 pm.*

Stop recording, edit the draft and send it. When the agent calls `voice_pilot`, a small borderless strip appears at the bottom of the screen. Press **Y** to save and open the note in Notepad, or **Esc / N** to cancel. If another app has focus, click a button. The request expires after 75 seconds.

| Try saying | What happens |
| --- | --- |
| 打开计算器 / 打开空白记事本 | Opens Calculator or a blank Notepad window without an extra prompt. |
| 在京东和淘宝搜降噪耳机 | Opens JD and Taobao searches in your browser. Short, ordinary queries go straight to both sites. Unusual or potentially sensitive terms prompt first. Use public keywords only. |
| 帮我记一张便签：… | After confirmation, creates a new UTF-8 text file in `%LOCALAPPDATA%\LuckyDive\Notes`. |

The search action opens tabs; you review the prices and handle any sign-in. The plugin only exposes these shortcuts and a status check. DSH permissions still apply.

## Install on Windows 11 x64

1. Open **DSH Desktop 0.3.0-rc.3** once, configure a tool-capable model and quit from the system tray.
2. Install [PowerShell 7.2+](https://github.com/PowerShell/PowerShell/releases), [Node.js](https://nodejs.org/) (recommended: 24.x ≥ 24.22.3 with npm) and [uv](https://docs.astral.sh/uv/). Extract the plugin to a permanent folder.
3. Open a terminal in the folder containing `setup.ps1` and run:

```powershell
pwsh -File .\setup.ps1
```

Setup needs internet access for Python 3.11, dependencies and Whisper base. It backs up the desktop profile’s `cordis.patch.yml` and registers the plugin by path. Restart DSH. Already have dictation or prefer typing? Add `-ToolsOnly` to skip speech setup.

**Speech stays local.** [faster-whisper](https://github.com/SYSTRAN/faster-whisper) transcribes Mandarin on your CPU. The plugin does not save recordings. Sent messages go to the model configured in DSH.

**Only getting a text reply?** Ask the agent to call `voice_pilot` with action `status`. If no tool result appears, check the model and session permissions. Run `node check.mjs` in the installation folder to check the local components.

**Remove:** Quit DSH, run `pwsh -File .\setup.ps1 -Uninstall` from the same folder, then remove the folder. Notes, profile backups and cached models remain.

Interaction inspiration: [Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315) · [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) · [Steelman-Labs/open-skydive](https://github.com/Steelman-Labs/open-skydive)

[MIT](LICENSE) · [free2ing（零西）](https://github.com/fofc12) · [Issues](https://github.com/fofc12/luckydive/issues)

## From the archive · Lucky Touch Input

The original keyboard made it easier to type into a remote Windows session from a phone or foldable. LuckyDive takes a different route: speaking to the agent. The two run separately. Installing LuckyDive will not start the keyboard.

[Touch source and guide](https://github.com/fofc12/luckydive/tree/legacy-touch#readme) · [Touch for Windows x64](https://github.com/fofc12/luckydive/releases/tag/v0.1.0-alpha.1)

### Main keyboard

![Lucky Touch Input main keyboard](assets/lucky-touch-input-main.png)

### Foldable remote session · conversation replaced with AI

![Foldable example: Codex above Lucky Touch Input and the taskbar; AI-replaced conversation](assets/foldable-uu-codex.png)

### Everyday layout

![Everyday layout: actual WinForms control rendering at 1280 pixels wide](assets/lucky-touch-input-everyday.png)

### Windows 11 · Alpha.1

![Alpha.1 Windows 11 acceptance at 1280×752](assets/lucky-touch-input-clean-win11-alpha1.png)
