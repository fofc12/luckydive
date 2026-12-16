# LuckyDive

> **在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？**
>
> How can we make it easier and more natural for people to communicate with AI agents in different situations?

[English](README.md) · [下载 Dive（DSH 插件）](https://github.com/fofc12/luckydive/releases/tag/v0.2.0-alpha.2) · [Touch 触控键盘](#touch--lucky-touch-input)

LuckyDive 有两个独立产品，按需安装，互不依赖。目前主推 Dive。

- **Dive（DSH 插件）** · 需先安装 [DeepSeek Harness 桌面端](https://github.com/deepseek-ai/deepseek-harness)（DSH）。用普通话口述需求，改好文字再发给 Agent。
- **Touch（独立键盘）** · 无需 DSH。 用手机或折叠屏远控 Windows 时，用屏幕键盘移动光标、修改提示词、按组合键。

## Dive：说一句，按一个键

在 DSH 标准模式点麦克风，说「帮我记一张便签：明天下午三点，讨论项目计划。」核对文字并发送，屏幕底部会出现确认条：

![便签确认条：N 取消，Y 确认](assets/dive-confirm.jpg)

按 **Y** 保存并打开记事本，按 **N** 或 **Esc** 取消。也可以点按钮。75 秒无操作自动取消。

打开计算器、空白记事本无需额外确认。试试「在京东和淘宝搜降噪耳机」：普通短关键词会直接发给两站，只打开搜索页。请只用公开关键词。

## 安装 · Windows 11 x64

1. 启动一次 **DSH Desktop 0.3.0-rc.3**，配置支持工具调用的模型，再从托盘退出。
2. 装好 [PowerShell 7.2+](https://github.com/PowerShell/PowerShell/releases)、[Node.js](https://nodejs.org/)（24.x ≥ 24.22.3，含 npm）和 [uv](https://docs.astral.sh/uv/)。解压到固定目录，运行 `pwsh -File .\setup.ps1`，重启 DSH。

<details>
<summary>仅装工具、隐私与卸载</summary>

首次安装会联网准备 Python 3.11 和依赖，备份 DSH 桌面配置。已有听写工具可加 `-ToolsOnly` 跳过语音安装。

[faster-whisper](https://github.com/SYSTRAN/faster-whisper) 在本机转写，不保存录音。发送后的文字由 DSH 配置的模型处理。便签在 `%LOCALAPPDATA%\LuckyDive\Notes`。

运行 `node check.mjs` 检查组件。卸载时退出 DSH，在原目录运行 `pwsh -File .\setup.ps1 -Uninstall`，便签和缓存会保留。

</details>

交互灵感来自 [Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315) · [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) · [Steelman-Labs/open-skydive](https://github.com/Steelman-Labs/open-skydive)

[Issues](https://github.com/fofc12/luckydive/issues)

---

## Touch · Lucky Touch Input

[Touch 源码与用法](https://github.com/fofc12/luckydive/blob/touch/README.zh-CN.md) · [下载 Touch · Windows x64](https://github.com/fofc12/luckydive/releases/tag/v0.1.0-alpha.1)

| 主键盘 | 折叠屏远控（对话经 AI 替换） |
| --- | --- |
| ![Lucky Touch Input 主键盘界面](assets/lucky-touch-input-main.png) | ![折叠屏使用示例：Codex 在上、键盘与任务栏在下；聊天区经 AI 替换](assets/foldable-uu-codex.png) |
| 常用布局 | Windows 11 实测 |
| ![常用布局，1280 像素宽的实际控件绘制](assets/lucky-touch-input-everyday.png) | ![Alpha.1 在 Windows 11 上的 1280×752 验收界面](assets/lucky-touch-input-clean-win11-alpha1.png) |

## 许可证

[MIT](LICENSE)

<details>
<summary>作者与支持</summary>

作者：free2ing（零西） · haoyun100@foxmail.com

如果 Dive 或 Touch 让你和 Agent 交流时更顺手了，欢迎请我喝杯咖啡。谢谢你支持我继续探索新的输入方式。

<img src="assets/support-alipay.png" alt="支付宝支持" width="120">
<img src="assets/support-wechat.png" alt="微信支持" width="120">

</details>

---

**你在哪个场景下，最想换一种方式和 Agent 交流？** [聊聊你的使用场景 →](https://github.com/fofc12/luckydive/issues)
