# ![LuckyDive · One agent. Many ways in.](assets/luckydive.svg)

[English](README.md) · [首页](https://github.com/fofc12/luckydive/blob/main/README.zh-CN.md) · [Dive](https://github.com/fofc12/luckydive/blob/main/README.zh-CN.md#dive) · **Touch** · [反馈](https://github.com/fofc12/luckydive/issues)

> **在不同场景下，怎样让人更自然、更方便地与 AI 智能体交流？**
>
> How can we make it easier and more natural for people to communicate with AI agents in different situations?

| 你想做什么？ | 选哪个？ | Windows 11 x64 |
| --- | --- | --- |
| 对着电脑说出需求，改好再发给 Agent | [**Dive**](https://github.com/fofc12/luckydive/blob/main/README.zh-CN.md#dive) · 需安装 DSH 桌面端 | [下载语音插件 ↗](https://github.com/fofc12/luckydive/releases/tag/dive-v0.3.0-alpha.1) |
| 用手机远控电脑，补一句话或改几个字 | [**Touch**](#touch) · 独立运行 | [下载触控键盘 ↗](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1) |

## Touch

**Lucky Touch Input** 是独立的 Windows 触控键盘。解压 [Touch 便携包](https://github.com/fofc12/luckydive/releases/tag/touch-v0.2.0-alpha.1)，在 Windows 主机上运行 `LuckyTouchInput.exe`。已包含 .NET 运行时，无需 DSH、管理员权限或账号。

先点要输入的位置。默认只在右侧显示一条轻条，点 **短语** 才展开下一行选项。下图是两种状态的实际控件渲染。

<img src="assets/touch-dock.png" alt="Touch 轻条：短语、键盘、隐藏" width="184">　<img src="assets/touch-phrases.png" alt="点短语后显示：先看方案、继续、查遗漏、做总结、返回" width="500">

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

### 只在需要时展开

- **改字**：点「键盘」展开，点一次 `—` 收回。新安装默认自由悬浮，不改动前台窗口。升级会保留原有窗口模式和布局。
- **腾出整个屏幕**：点「隐藏」收进托盘。单击托盘图标叫回轻条，双击或再运行一次 EXE 打开键盘。点 `×` 退出。
- **偶尔才用**：右键托盘 → **启动时 → 仅驻留托盘**。想把轻条换到另一边，可选「轻条靠左」。
- **长时间远控**：点模式按钮切到「跟随前台」或「固定应用」，为键盘让出空间。设置里可换标准、手机大键和常用布局。遇到 Windows 键盘默认自动让位。

包暂未签名。请核对发布页的 SHA-256。升级前先退出正在运行的 Touch。设置、会话片段和按键处理都在本机完成。

[布局、快捷键和升级](docs/TOUCH.zh-CN.md) · [折叠屏与 UU 远控](docs/FOLDABLE-UU.md) · [隐私](docs/PRIVACY.md) · [测试记录](docs/VALIDATION.md) · [贡献](CONTRIBUTING.md)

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
