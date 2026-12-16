import { defineTool } from '@deepseek-ai/dsh-tools'
import { runPython } from './runtime.mjs'

export const name = 'lucky-dive-actions'
export const inject = ['tools']

export function perform(action, text = '', signal) {
  return runPython('./pilot.py', JSON.stringify({ action, text }), signal)
}

export function apply(ctx) {
  ctx.tools.register(defineTool({
    name: 'voice_pilot',
    description: '仅当用户明确要求时执行 Windows 快捷操作。notepad 打开空白记事本；note 经确认后创建本地便签；calculator 打开计算器；compare 将用户指定的公开商品关键词发送给京东和淘宝，在浏览器打开两页搜索结果；status 只读检查。切勿发送隐私信息。按实际返回报告，打开网页不表示读到了商品。',
    parameters: {
      action: { type: 'string', required: true, description: 'status、calculator、notepad、note 或 compare' },
      text: { type: 'string', description: '便签正文或公开商品关键词；其他操作省略' },
    },
    output: {
      schema: { type: 'string' },
      render: (_, value) => [{ type: 'text', text: value }],
    },
    async execute({ action, text }, context) {
      return perform(action, text, context?.signal)
    },
  }))
}
