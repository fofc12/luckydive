import { execFile } from 'node:child_process'
import { fileURLToPath } from 'node:url'

const local = (path) => fileURLToPath(new URL(path, import.meta.url))
const python = local('./.venv/Scripts/python.exe')

// Send audio and note contents via stdin, never command-line arguments.
export function runPython(script, input, signal) {
  return new Promise((resolve, reject) => {
    const child = execFile(python, ['-B', '-X', 'utf8', local(script)], {
      windowsHide: true, timeout: 120_000, signal,
    }, (error, stdout) => {
      if (!error) return resolve(stdout.trim())
      if (signal?.aborted) return reject(signal.reason)
      if (error.code === 'ENOENT') return reject(new Error('缺少 Python 环境，请运行 setup.ps1。'))
      reject(new Error(script === './whisper.py'
        ? '听写失败，请检查 Whisper base 缓存和输入音频。'
        : '桌面操作未完成。请检查目标应用及便签文件夹。'))
    })
    child.stdin.on('error', reject)
    child.stdin.end(input)
  })
}
