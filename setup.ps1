#requires -Version 7.2
[CmdletBinding()]
param(
    [switch]$ToolsOnly,
    [switch]$Uninstall,
    [switch]$EditPhrases,
    [string]$DshHome = $(if ($env:DSH_HOME) { $env:DSH_HOME } else { Join-Path $HOME '.dsh' })
)
$ErrorActionPreference = 'Stop'
if ($EditPhrases) {
    if ($Uninstall -or $ToolsOnly) { throw '请单独使用 -EditPhrases。' }
    $python = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
    if (!(Test-Path -LiteralPath $python)) { throw '请先安装 Dive。' }
    & $python -B (Join-Path $PSScriptRoot 'phrases.py')
    if ($LASTEXITCODE) { throw '无法打开短语文件。' }
    return
}
$patch = Join-Path $DshHome 'profiles/desktop/cordis.patch.yml'
if (!(Test-Path -LiteralPath $patch -PathType Leaf)) {
    throw "先运行一次 DSH Desktop，退出托盘后重试。未找到 $patch"
}
$patch = (Resolve-Path -LiteralPath $patch).Path
$activeHome = if ($env:DSH_HOME) { $env:DSH_HOME } else { Join-Path $HOME '.dsh' }
if ($patch -eq (Join-Path $activeHome 'profiles/desktop/cordis.patch.yml') -and
    (Get-Process 'DeepSeek Harness' -ErrorAction SilentlyContinue)) {
    throw '请在系统托盘完全退出 DSH Desktop 后再运行。'
}
$begin = '# BEGIN luckydive'
$end = '# END luckydive'
$old = [IO.File]::ReadAllText($patch)
$newline = if ($old.Contains("`r`n")) { "`r`n" } elseif ($old.Contains("`n")) { "`n" } else { [Environment]::NewLine }
$pattern = '(?ms)^# BEGIN luckydive\r?\n.*?^# END luckydive\r?(\n|\z)'
$base = [regex]::Replace($old,$pattern,'')
if ($base.Contains($begin) -or $base.Contains($end) -or $base -match '(?m)^\s*- id: lucky-dive-') {
    throw '配置块已被改写。请先检查 desktop/cordis.patch.yml，避免覆盖已有改动。'
}
if ($Uninstall) {
    $new = if ($old -cne $base -and !$base.Trim()) { "[]$newline" } else { $base }
} else {
    if ($base -match '(?m)^\s*- id: (honor-pilot|voice-pilot)\s*$') {
        throw '已存在 voice_pilot 工具，请先停用旧版。'
    }
    if (!$ToolsOnly -and $base -match '(?im)(speech-to-text|ui-voice-input|voice-input-bundle)') {
        throw '已有语音插件。请关闭原有语音插件，或加 -ToolsOnly 保留现有输入方式。'
    }
    $root = $PSScriptRoot.Replace('\','/').Replace("'","''")
    $block = @"
$begin
- insert:
    - id: lucky-dive-actions
      name: '$root/pilot.mjs'
"@
    if (!$ToolsOnly) {
        $block += [Environment]::NewLine + @"
    - id: speech-to-text
      name: '@deepseek-ai/dsh-experimental-speech-to-text'
      config:
        defaultProvider: lucky-dive-whisper
        autoOrder: [lucky-dive-whisper]
    - id: lucky-dive-voice
      name: '$root/voice.mjs'
    - id: api-speech-to-text
      name: '@deepseek-ai/dsh-experimental-api-speech-to-text'
    - id: ui-voice-input
      name: '@deepseek-ai/dsh-experimental-client-ui-voice-input'
"@
    }
    if ($base.Trim() -eq '[]') { $base = '' }
    if ($base.Trim() -and $base -notmatch '(?m)^-\s') {
        if ($base -match '(?m)^(?!\s*(?:#|$)).+') { throw '无法识别原有配置结构，未写入。' }
    }
    # Leave existing comments, blank lines and line endings untouched.
    if ($base.Length -and !$base.EndsWith("`n")) { $base += $newline }
    $new = $base + ($block -replace '\r?\n',$newline) + $newline + $end + $newline
    Push-Location $PSScriptRoot
    try {
        $node = [version](node -p 'process.versions.node')
        if (!(($node.Major -eq 24 -and $node -ge [version]'24.22.3') -or $node -ge [version]'26.13.1')) {
            throw '请使用 Node 24.22.3+ (24.x) 或 26.13.1+。'
        }
        # A different Node installation's npm.cmd can silently select its own node.exe.
        $npm = (Get-Command npm.cmd -CommandType Application).Source
        $cli = Join-Path (Split-Path $npm) 'node_modules/npm/bin/npm-cli.js'
        $flags = @('ci','--ignore-scripts','--no-audit','--no-fund','--prefer-offline')
        if (Test-Path -LiteralPath $cli) { node $cli @flags } else { & $npm @flags }
        if ($LASTEXITCODE) { throw 'npm 安装失败。' }
        $python = '.\.venv\Scripts\python.exe'
        if (!(Test-Path $python)) {
            uv venv --python 3.11 .venv
            if ($LASTEXITCODE) { throw 'Python 环境创建失败。' }
        }
        if ($ToolsOnly) { uv pip install --python $python pywin32==311 }
        else { uv pip install --python $python -r requirements.txt }
        if ($LASTEXITCODE) { throw 'Python 依赖安装失败。' }
        if (!$ToolsOnly) {
            # A cached model should work without a round trip to the model hub.
            & $python -B -c "from faster_whisper import WhisperModel
from huggingface_hub.utils import LocalEntryNotFoundError
try:
    WhisperModel('base', device='cpu', compute_type='int8', local_files_only=True)
except (LocalEntryNotFoundError, FileNotFoundError, RuntimeError):
    WhisperModel('base', device='cpu', compute_type='int8')"
            if ($LASTEXITCODE) { throw 'Whisper base 未准备好，未修改 DSH。' }
        }
        node check.mjs
        if ($LASTEXITCODE) { throw '本机工具检查失败。' }
    } finally { Pop-Location }
}
if ($new -ceq $old) { Write-Host '配置无需更改。'; return }
if ([IO.File]::ReadAllText($patch) -cne $old) { throw '安装期间配置发生变化，已停止写入。' }
$backup = "$patch.dive-$(Get-Date -Format yyyyMMdd-HHmmss-fff).bak"
$tmp = "$patch.$([guid]::NewGuid()).tmp"
[IO.File]::WriteAllText($tmp,$new,[Text.UTF8Encoding]::new($false))
[IO.File]::Replace($tmp,$patch,$backup)
Write-Host "DSH 配置已更新。备份：$backup"
if ($Uninstall) { Write-Host '已移除插件注册。' }
else { Write-Host '请重新打开 DSH，在标准模式试用。请保留当前目录。' }
