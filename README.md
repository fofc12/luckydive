# ![LuckyDive · One agent. Many ways in.](assets/luckydive.svg)

[简体中文](README.zh-CN.md) · **Home** · [Dive](#dive) · [Touch](https://github.com/fofc12/luckydive/tree/touch#touch) · [Feedback](https://github.com/fofc12/luckydive/issues)

> **How can we make it easier and more natural for people to communicate with AI agents in different situations?**
>
> 在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？

| On Windows 11 x64 | Choose | Download |
| --- | --- | --- |
| Dictate in Mandarin, then edit before sending | [**Dive**](#dive) · requires DSH Desktop | [Voice plugin ↗](https://github.com/fofc12/luckydive/releases/tag/dive-v0.3.0-alpha.1) |
| Edit prompts on a tablet or remote PC | [**Touch**](https://github.com/fofc12/luckydive/tree/touch#touch) · standalone | [Touch keyboard ↗](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1) |

**One prompt, two ways in.** Say “短语，先看方案” in Dive or tap **短语 → 先看方案** in Touch. Install either one independently.

> 请先给我一个可执行的方案，等我确认后再动手。
>
> *Show me a plan I can follow. Wait for my approval before starting.*

Both leave you an editable Chinese draft. Neither presses Send.

<details>
<summary>Customize the four phrases</summary>

The defaults are **先看方案** (plan first), **继续** (continue), **查遗漏** (check for gaps) and **做总结** (summarize). Right-click the Touch tray icon → **编辑短语…**, or run `pwsh -File .\setup.ps1 -EditPhrases` in your Dive folder. Either opens the same local file in Notepad.

```text
先看方案=请先给我一个可执行的方案，等我确认后再动手。
做复盘=请总结这次尝试中有效的方法、遇到的问题和下一步。
```

Save as UTF-8, one `name=text` per line. The first four distinct valid names win. Use 1–6 letters, Chinese characters or digits and a single line of up to 500 UTF-16 units. Reopen the row or dictate again to reload. Saying “继续” without the prefix stays ordinary dictation.

`%LOCALAPPDATA%\LuckyDive\phrases.txt` is plain text. Keep secrets out. A missing, oversized (>16 KiB) or empty file uses the built-ins.

</details>

## Dive

**Our current focus · a plugin for [DeepSeek Harness Desktop](https://github.com/deepseek-ai/deepseek-harness) (DSH).** Tap the microphone in standard mode, speak Mandarin, then edit and send the draft.

1. Launch DSH Desktop once, configure a tool-capable model and quit from the tray. Tested with `0.3.0-rc.3`.
2. Install [PowerShell 7.2+](https://github.com/PowerShell/PowerShell/releases), [Node.js](https://nodejs.org/) (recommended: 24.x ≥ 24.22.3 with npm) and [uv](https://docs.astral.sh/uv/).
3. Extract the [Dive ZIP](https://github.com/fofc12/luckydive/releases/tag/dive-v0.3.0-alpha.1) to a permanent folder. Run `pwsh -File .\setup.ps1` there, then reopen DSH.

Try “帮我记一张便签：明天下午三点，讨论项目计划。” (Make a note: discuss the project plan tomorrow at 3 pm.) Once you send it and the agent calls the notes tool, this strip appears at the bottom of the screen:

![Note confirmation strip: N cancels, Y saves](assets/dive-confirm.jpg)

Press **Y** to save and open the note in Notepad. Press **N** or **Esc** to cancel. Both buttons are clickable. After 75 seconds it cancels automatically.

Calculator and blank Notepad windows open without an extra prompt. Shopping searches send ordinary short keywords directly to JD and Taobao and open two search pages. Use public terms only. Review the results in your browser.

<details>
<summary>Already use dictation? Setup options, privacy and removal</summary>

- Setup prepares Python 3.11, dependencies and a model, then backs up and updates your DSH desktop profile. It looks for a cached Whisper base model first. Missing components need internet access.
- Add `-ToolsOnly` to keep your current speech plugin and install just the desktop actions. Spoken phrases require Dive's speech provider.
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) transcribes locally. Dive does not save audio. Sent text goes to your configured DSH model. Notes live in `%LOCALAPPDATA%\LuckyDive\Notes`.
- Check the tools with `node check.mjs`. To remove Dive, quit DSH and run `pwsh -File .\setup.ps1 -Uninstall` in the original folder. Notes, phrases and caches remain.

</details>

Interaction inspiration: [Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315) · [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) · [Steelman-Labs/open-skydive](https://github.com/Steelman-Labs/open-skydive)

---

## Touch · Lucky Touch Input

**Standalone, no DSH required.** Run `LuckyTouchInput.exe` on the Windows host. Focus the field and pick a phrase. Expand the keyboard only when you need to edit. A fresh install leaves other windows in place.

<img src="assets/touch-dock.png" alt="Touch dock: phrases, keyboard, hide" width="184">　<img src="assets/touch-phrases.png" alt="Touch phrase row: plan first, continue, check, summarize, back" width="500">

These are renders of the actual dock and phrase row. Tap **隐藏** to park in the tray or choose tray-only startup.

[Touch guide and source](https://github.com/fofc12/luckydive/tree/touch#touch) · [Download the keyboard](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1)

### Touch on a foldable

<img src="assets/foldable-uu-codex.png" width="508" alt="Foldable running a remote Windows session via UU, with Codex above Touch and the taskbar. Private chat replaced using AI.">

An early photo of the full keyboard in use. The private title and chat were replaced using AI.

<details>
<summary>See the main keyboard, Everyday layout and Windows 11 screenshot</summary>

**Main keyboard**

![Lucky Touch Input main keyboard](assets/lucky-touch-input-main.png)

**Everyday layout · WinForms control render**

![Staggered rows, Ctrl and arrow keys](assets/lucky-touch-input-everyday.png)

**Windows 11 · Touch 0.1.0-alpha.1**

![Windows 11 acceptance at 1280×752](assets/lucky-touch-input-clean-win11-alpha1.png)

</details>

## License

[MIT](LICENSE)

<details>
<summary>Author and support</summary>

Author: free2ing (零西) · [haoyun100@foxmail.com](mailto:haoyun100@foxmail.com)

If Dive or Touch has made it easier to talk to your agent, you can buy me a coffee. Thanks for helping me explore new ways to interact with AI.

<img src="assets/support-alipay.png" alt="Support via Alipay" width="120">
<img src="assets/support-wechat.png" alt="Support via WeChat" width="120">

</details>

---

**When do you wish you had a different way to talk to your agent?** [Tell us about it →](https://github.com/fofc12/luckydive/issues/new?template=use_case.yml)
