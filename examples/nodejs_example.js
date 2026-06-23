/**
 * 蓝鹰AI网关 - Node.js调用示例
 * BlueEagle AI Gateway - Node.js Usage Examples
 *
 * 依赖安装:
 *     npm install openai
 *
 * 文档: https://ahg.codes
 */

import OpenAI from 'openai';

// ============================================
// 配置区域 - 修改为您的API Key
// ============================================
const API_KEY = 'YOUR_API_KEY';
const BASE_URL = 'https://ahg.codes/v1';

const client = new OpenAI({
  apiKey: API_KEY,
  baseUrl: BASE_URL,
});

async function chatCompletion() {
  /** 基础对话示例 */
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'Hello, BlueEagle!' },
    ],
  });
  console.log(response.choices[0].message.content);
}

async function streamChat() {
  /** 流式输出示例 */
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [{ role: 'user', content: '讲一个关于蓝鹰的故事' }],
    stream: true,
  });

  for await (const chunk of stream) {
    process.stdout.write(chunk.choices[0]?.delta?.content || '');
  }
  console.log();
}

async function multiModelSwitch() {
  /** 多模型切换示例 */
  const models = ['gpt-4o', 'claude-3-5-sonnet', 'gemini-1.5-pro'];
  for (const model of models) {
    const response = await client.chat.completions.create({
      model,
      messages: [{ role: 'user', content: '用一句话介绍自己' }],
    });
    console.log(`[${model}] ${response.choices[0].message.content}\n`);
  }
}

// 运行示例
console.log('='.repeat(50));
console.log('蓝鹰AI网关 - Node.js示例');
console.log('='.repeat(50));
streamChat().catch(console.error);
