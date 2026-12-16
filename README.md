# ![LuckyDive · One agent. Many ways in.](assets/luckydive.svg)

[简体中文](README.zh-CN.md) · [Home](https://github.com/fofc12/luckydive/tree/main) · [Dive](https://github.com/fofc12/luckydive/tree/main#dive) · **Touch** · [Feedback](https://github.com/fofc12/luckydive/issues)

> **How can we make it easier and more natural for people to communicate with AI agents in different situations?**
>
> 在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？

| On Windows 11 x64 | Choose | Download |
| --- | --- | --- |
| Dictate in Mandarin, then edit before sending | [**Dive**](https://github.com/fofc12/luckydive/tree/main#dive) · requires DSH Desktop | [Voice plugin ↗](https://github.com/fofc12/luckydive/releases/tag/dive-v0.3.0-alpha.1) |
| Edit prompts on a tablet or remote PC | [**Touch**](#touch) · standalone | [Touch keyboard ↗](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1) |

## Touch

**Lucky Touch Input** is a standalone touch keyboard. Extract the [Touch portable ZIP](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1) and run `LuckyTouchInput.exe` on the Windows host. The runtime is included. No DSH, account or administrator rights required.

Tap the destination first. The small dock on the right expands into a row when you tap **短语**. Both views below are rendered from the actual controls. The interface is in Simplified Chinese.

<img src="assets/touch-dock.png" alt="Touch dock: phrases, keyboard, hide" width="184">　<img src="assets/touch-phrases.png" alt="Touch phrase row: plan first, continue, check, summarize, back" width="500">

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

### Keep your screen clear

- **Edit**: tap 键盘 for the keyboard and `—` once to collapse. A fresh install floats without resizing other apps. Upgrades keep your existing mode and layout.
- **Hide**: tap 隐藏 to park in the tray. Click the icon to restore the dock. Double-click it or relaunch the EXE for the keyboard. Tap `×` to quit.
- **Occasional use**: right-click the tray icon → **启动时 → 仅驻留托盘** for tray-only startup. Choose 轻条靠左 to move the dock to the left.
- **Long sessions**: switch to 跟随前台 (follow) or 固定应用 (pin) to make room for the keyboard. Settings offer Standard, Phone and Everyday layouts. Windows keyboards take priority by default.

The portable build is unsigned. Compare its SHA-256 with the release download. Exit Touch before upgrading. Key handling, snippets and preferences stay local to the Windows host.

[Layouts, shortcuts and updates](docs/TOUCH.md) · [Foldable setup](docs/FOLDABLE-UU.md#english) · [Privacy](docs/PRIVACY.md) · [Validation](docs/VALIDATION.md) · [Contributing](CONTRIBUTING.md)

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
