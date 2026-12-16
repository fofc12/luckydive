import assert from 'node:assert/strict'
import { apply, perform } from './pilot.mjs'
import { transcribe } from './voice.mjs'
import { readFile } from 'node:fs/promises'

const tools = []
apply({ tools: { register: (tool) => tools.push(tool.name) } })
assert.deepEqual(tools, ['voice_pilot'])
assert.match(await perform('status'), /LuckyDive/)
assert.match(await perform('unknown'), /未执行/)
assert.match(await perform('compare', ' '), /未执行/)
console.log('OK · voice_pilot')
if (process.argv[2]) {
  const audio = await readFile(process.argv[2])
  const { text, audioSeconds } = await transcribe({ audio }, new AbortController().signal)
  console.log('Whisper ·', audioSeconds, 's ·', text)
}
