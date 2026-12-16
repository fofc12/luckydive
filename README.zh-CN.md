# ![LuckyDive · One agent. Many ways in.](assets/luckydive.svg)

[English](README.md) · **首页** · [Dive](#dive) · [Touch](https://github.com/fofc12/luckydive/blob/touch/README.zh-CN.md#touch) · [反馈](https://github.com/fofc12/luckydive/issues)

> **在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？**
>
> How can we make it easier and more natural for people to communicate with AI agents in different situations?

| 你想做什么？ | 选哪个？ | Windows 11 x64 |
| --- | --- | --- |
| 对着电脑说出需求，改好再发给 Agent | [**Dive**](#dive) · 需安装 DSH 桌面端 | [下载语音插件 ↗](https://github.com/fofc12/luckydive/releases/tag/dive-v0.3.0-alpha.1) |
| 用手机远控电脑，补一句话或改几个字 | [**Touch**](https://github.com/fofc12/luckydive/blob/touch/README.zh-CN.md#touch) · 独立运行 | [下载触控键盘 ↗](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1) |

**同一句提示词，两种输入方式。** 在 Dive 说「短语，先看方案」，或在 Touch 点 **短语 → 先看方案**。只装一个就能用。

> 请先给我一个可执行的方案，等我确认后再动手。

两边都只填入草稿，发送前可以改。

<details>
<summary>把四条短语换成自己的</summary>

默认是 **先看方案、继续、查遗漏、做总结**。Touch 右键托盘图标 → **编辑短语…**；Dive 在安装目录运行 `pwsh -File .\setup.ps1 -EditPhrases`。任选一个，就能用记事本编辑同一份本地文件。

```text
先看方案=请先给我一个可执行的方案，等我确认后再动手。
做复盘=请总结这次尝试中有效的方法、遇到的问题和下一步。
```

保存为 UTF-8。每行 `名称=正文`，取前四个不同的有效名称。名称用 1–6 个汉字、字母或数字，正文限单行、最多 500 个 UTF-16 单元。下次听写或重新点“短语”时生效。只说「继续」会按普通听写处理。

文件在 `%LOCALAPPDATA%\LuckyDive\phrases.txt`，明文保存，请勿写入密码。文件缺失、超出 16 KiB 或没有有效行时使用内置短语。

</details>

## Dive

**当前主推 · [DeepSeek Harness 桌面端](https://github.com/deepseek-ai/deepseek-harness)（DSH）插件。** 在标准模式点麦克风，说普通话，核对草稿后再发送。

1. 启动一次 DSH Desktop，配置支持工具调用的模型，再从托盘退出。已验证版本：`0.3.0-rc.3`。
2. 准备 [PowerShell 7.2+](https://github.com/PowerShell/PowerShell/releases)、[Node.js](https://nodejs.org/)（推荐 24.x ≥ 24.22.3，含 npm）和 [uv](https://docs.astral.sh/uv/)。
3. 将 [Dive 压缩包](https://github.com/fofc12/luckydive/releases/tag/dive-v0.3.0-alpha.1) 解压到固定目录，在里面运行 `pwsh -File .\setup.ps1`，再打开 DSH。

试试说「帮我记一张便签：明天下午三点，讨论项目计划。」发送后，Agent 调用便签工具时，屏幕底部会出现这条确认栏：

![便签确认条：N 取消，Y 确认](assets/dive-confirm.jpg)

按 **Y** 保存并打开记事本，**N** 或 **Esc** 取消。也能直接点按钮。75 秒无操作自动取消。

打开计算器、空白记事本无需额外确认。说「在京东和淘宝搜降噪耳机」，普通短关键词会直接发给两站并打开搜索页。只用公开关键词，结果由你在浏览器里查看。

<details>
<summary>已有听写工具？安装选项、隐私与卸载</summary>

- 安装器先备好 Python 3.11、依赖和模型，再备份并更新 DSH 桌面配置。有 Whisper base 缓存会先复用。首次准备缺少的组件需要联网。
- 已有听写插件请加 `-ToolsOnly`，只装桌面工具。语音短语需要 Dive 的听写组件。
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 在本机转写。Dive 不保存录音；发送后的文字由 DSH 配置的模型处理。便签保存在 `%LOCALAPPDATA%\LuckyDive\Notes`。
- 在安装目录运行 `node check.mjs` 检查工具。卸载时退出 DSH，运行 `pwsh -File .\setup.ps1 -Uninstall`。便签、短语与缓存保留。

</details>

交互灵感来自 [Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315) · [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) · [Steelman-Labs/open-skydive](https://github.com/Steelman-Labs/open-skydive)

---

## Touch · Lucky Touch Input

**独立运行，无需 DSH。** 在 Windows 主机上运行 `LuckyTouchInput.exe`。先点输入框，再用轻条插入短语；需要改字时才展开键盘。新安装默认不调整其他窗口。

<img src="assets/touch-dock.png" alt="Touch 轻条：短语、键盘、隐藏" width="184">　<img src="assets/touch-phrases.png" alt="点短语后显示：先看方案、继续、查遗漏、做总结、返回" width="500">

轻条和短语栏为实际控件渲染。点 **隐藏** 就收进托盘，也可以设为启动时仅驻留托盘。

[Touch 使用指南与源码](https://github.com/fofc12/luckydive/blob/touch/README.zh-CN.md#touch) · [下载独立键盘](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1)

### 在折叠屏上使用 Touch

<img src="assets/foldable-uu-codex.png" width="508" alt="折叠屏用 UU 远控 Windows：上方是 Codex，下方是 Touch 键盘和任务栏。私人对话经 AI 替换。">

作者早期实拍，私人标题和对话已用 AI 替换。图中用的是完整键盘。

<details>
<summary>展开看主键盘、常用布局与 Windows 11 截图</summary>

**主键盘**

![Lucky Touch Input 主键盘界面](assets/lucky-touch-input-main.png)

**常用布局 · WinForms 控件渲染**

![常用布局的错位字母行、Ctrl 和方向键](assets/lucky-touch-input-everyday.png)

**Windows 11 · Touch 0.1.0-alpha.1**

![在 Windows 11 上的 1280×752 验收界面](assets/lucky-touch-input-clean-win11-alpha1.png)

</details>

## 许可证

[MIT](LICENSE)

<details>
<summary>作者与支持</summary>

作者：free2ing（零西） · [haoyun100@foxmail.com](mailto:haoyun100@foxmail.com)

如果 Dive 或 Touch 让你和 Agent 交流时更顺手了，欢迎请我喝杯咖啡。谢谢你支持我继续探索新的输入方式。

<img src="assets/support-alipay.png" alt="支付宝支持" width="120">
<img src="assets/support-wechat.png" alt="微信支持" width="120">

</details>

---

**你在哪个场景下，最想换一种方式和 Agent 交流？** [聊聊你的使用场景 →](https://github.com/fofc12/luckydive/issues/new?template=use_case.yml)
