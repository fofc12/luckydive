# LuckyDive

> **在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？**
>
> How can we make it easier and more natural for people to communicate with AI agents in different situations?

用手机远程操作电脑时，点几下屏幕可能最顺手；坐在电脑前，直接说出想法或许更快。从触控键盘到语音输入，LuckyDive 一直在探索这个问题。

**把想做的事说给 DSH 听。** 在 Windows 上用普通话起草消息，改好再发。打开计算器直接执行，写便签时才在屏幕底部轻轻问一句。

[English](README.md) · [下载 DSH 插件](https://github.com/fofc12/luckydive/releases/tag/v0.2.0-alpha.1) · [旧版触控键盘](#旧版相册--lucky-touch-input)

## 试试第一张便签

在 [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) 桌面端的标准模式，点输入框的麦克风，说：

> 帮我记一张便签：明天下午三点，讨论项目计划。

结束录音，核对文字后发送。模型调用 `voice_pilot` 时，屏幕底部会出现无边框确认条。按 **Y** 或点「确认」，记事本就会打开新文件。**Esc / N** 取消，75 秒不操作也会取消。切到其他应用后，可直接点按钮。

| 你说 | 插件做什么 |
| --- | --- |
| 打开计算器 / 打开空白记事本 | 直接启动，不额外询问 |
| 在京东和淘宝搜降噪耳机 | 用默认浏览器打开两个搜索页。普通短关键词直接发送给两站，特殊或疑似敏感内容先确认。请只用公开关键词 |
| 帮我记一张便签：…… | 确认后新建 UTF-8 文本，保存在 `%LOCALAPPDATA%\LuckyDive\Notes` |

搜索只负责打开网页，价格和登录状态需自行查看。插件只提供表中的固定操作和状态检查，DSH 自身的权限提示仍然有效。

## 安装 · Windows 11 x64

1. 先启动一次 **DSH Desktop 0.3.0-rc.3**，配好支持工具调用的模型，再从托盘完全退出。
2. 准备 [PowerShell 7.2+](https://github.com/PowerShell/PowerShell/releases)、[Node.js](https://nodejs.org/)（推荐 24.x ≥ 24.22.3，含 npm）和 [uv](https://docs.astral.sh/uv/)。解压插件到长期保留的目录。
3. 在含有 `setup.ps1` 的文件夹里打开终端，运行：

```powershell
pwsh -File .\setup.ps1
```

安装会联网准备 Python 3.11、依赖和 Whisper base 模型，备份桌面端的 `cordis.patch.yml`，再登记插件路径。重启 DSH 即可。已有听写插件或只想用文字？安装时加 `-ToolsOnly`，跳过语音模型。

**听写在本机，发送由你决定。** [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 在本机 CPU 上转写普通话。插件不保存录音。发送后的消息由 DSH 当前配置的模型处理，插件不附带模型账号。

如果只得到文字回复，先发「请调用 voice_pilot，action 设为 status」。看不到工具结果时，检查模型是否支持工具调用、当前会话是否允许使用工具。直接在安装目录运行 `node check.mjs` 可检查本机组件。

**卸载：** 完全退出 DSH，在原目录运行 `pwsh -File .\setup.ps1 -Uninstall`，再移走目录。便签、配置备份和模型缓存会保留。

交互灵感来自 [Skydive](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315) · [ThinkFlowLab/openSkydive](https://github.com/ThinkFlowLab/openSkydive) · [Steelman-Labs/open-skydive](https://github.com/Steelman-Labs/open-skydive)

[MIT](LICENSE) · [free2ing（零西）](https://github.com/fofc12) · [Issues](https://github.com/fofc12/luckydive/issues)

## 旧版相册 · Lucky Touch Input

以前，我们在手机和折叠屏上给远程电脑留出一块好用的键盘。现在，我们试着让人直接说出想做的事。两代产品独立使用，安装 LuckyDive 不会启动触控键盘。

[旧版源码与用法](https://github.com/fofc12/luckydive/tree/legacy-touch#readme) · [下载旧版 Windows x64](https://github.com/fofc12/luckydive/releases/tag/v0.1.0-alpha.1)

### 主键盘

![Lucky Touch Input 主键盘界面](assets/lucky-touch-input-main.png)

### 折叠屏远控 · 对话内容经 AI 替换

![折叠屏使用示例：Codex 在上、键盘与任务栏在下；聊天区经 AI 替换](assets/foldable-uu-codex.png)

### 常用布局

![常用布局，1280 像素宽的实际控件绘制](assets/lucky-touch-input-everyday.png)

### Windows 11 · Alpha.1

![Alpha.1 在 Windows 11 上的 1280×752 验收界面](assets/lucky-touch-input-clean-win11-alpha1.png)
