# LuckyDive

> **How can we make it easier and more natural for people to communicate with AI agents in different situations?**
>
> 在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？

[简体中文](README.zh-CN.md) · [Download Dive (DSH plugin)](https://github.com/fofc12/luckydive/releases/tag/v0.2.0-alpha.2) · [Touch keyboard](#touch--lucky-touch-input)

LuckyDive offers two independent products. Choose either one or use both. Our current focus is Dive.

- **Dive (DSH plugin)** · Requires [DeepSeek Harness Desktop](https://github.com/deepseek-ai/deepseek-harness) (DSH). Dictate in Mandarin, edit the draft and send it to your agent.
- **Touch (standalone keyboard)** · No DSH required. On a phone or foldable connected to a remote Windows PC, use an on-screen keyboard to move the cursor, edit prompts and enter key combinations.

## Dive: one sentence, one key

In DSH standard mode, tap the microphone and say “帮我记一张便签：明天下午三点，讨论项目计划。” (Make a note: discuss the project plan tomorrow at 3 pm.) Review and send the draft. This strip appears at the bottom of the screen:

![Note confirmation strip: N cancels, Y saves](assets/dive-confirm.jpg)

Press **Y** to save and open the note in Notepad, or **N** / **Esc** to cancel. You can also click either button. After 75 seconds the request expires.

Calculator and blank Notepad windows open without an extra prompt. For shopping searches, short ordinary keywords go directly to JD and Taobao. Only use public terms. You review the results in your browser.

## Install · Windows 11 x64

1. Open **DSH Desktop 0.3.0-rc.3**, configure a tool-capable model and quit from the tray.
2. Install [PowerShell 7.2+](https://github.com/PowerShell/PowerShell/releases), [Node.js](https://nodejs.org/) (24.x ≥ 24.22.3 with npm) and [uv](https://docs.astral.sh/uv/). Extract to a permanent folder, run `pwsh -File .\setup.ps1` there and restart DSH.

<details>
<summary>Tools only, privacy and removal</summary>

Setup downloads Python 3.11 and dependencies and backs up your DSH desktop profile. Add `-ToolsOnly` to skip speech setup if you already use dictation.

[faster-whisper](https://github.com/SYSTRAN/faster-whisper) transcribes locally without saving recordings. Sent text goes to your configured DSH model. Notes live in `%LOCALAPPDATA%\LuckyDive\Notes`.

Run `node check.mjs` to check local components. To remove, quit DSH and run `pwsh -File .\setup.ps1 -Uninstall` in the original folder. Notes and caches remain.

</details>

Interaction inspiration: [Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315) · [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) · [Steelman-Labs/open-skydive](https://github.com/Steelman-Labs/open-skydive)

[Issues](https://github.com/fofc12/luckydive/issues)

---

## Touch · Lucky Touch Input

[Touch source and guide](https://github.com/fofc12/luckydive/tree/touch#readme) · [Touch for Windows x64](https://github.com/fofc12/luckydive/releases/tag/v0.1.0-alpha.1)

| Main keyboard | Foldable remote session (AI-replaced chat) |
| --- | --- |
| ![Lucky Touch Input main keyboard](assets/lucky-touch-input-main.png) | ![Foldable example: Codex above Lucky Touch Input and the taskbar; AI-replaced conversation](assets/foldable-uu-codex.png) |
| Everyday layout | Windows 11 test |
| ![Everyday layout: actual WinForms control rendering at 1280 pixels wide](assets/lucky-touch-input-everyday.png) | ![Alpha.1 Windows 11 acceptance at 1280×752](assets/lucky-touch-input-clean-win11-alpha1.png) |

## License

[MIT](LICENSE)

<details>
<summary>Author and support</summary>

Author: free2ing (零西) · haoyun100@foxmail.com

If Dive or Touch has made it easier to talk to your agent, you can buy me a coffee. Thanks for helping me explore new ways to interact with AI.

<img src="assets/support-alipay.png" alt="Support via Alipay" width="120">
<img src="assets/support-wechat.png" alt="Support via WeChat" width="120">

</details>

---

**When do you wish you had a different way to talk to your agent?** [Tell us about it →](https://github.com/fofc12/luckydive/issues)
