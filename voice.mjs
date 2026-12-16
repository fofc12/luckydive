import { runPython } from './runtime.mjs'

export const name = 'lucky-dive-voice'
export const inject = ['speechToText']

export async function transcribe(input, signal) {
  const start = performance.now()
  const result = await runPython('./whisper.py', input.audio, signal)
  return { ...JSON.parse(result), inferenceSeconds: (performance.now() - start) / 1000 }
}

export function apply(ctx) {
  ctx.effect(() => ctx.speechToText.register({
    info: {
      id: 'lucky-dive-whisper', name: 'LuckyDive · 中文离线听写',
      languages: ['auto', 'zh'], location: 'host-local',
    },
    transcribe,
  }))
}
