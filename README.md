<div align="center">

[![Stars](https://img.shields.io/github/stars/blueeagle-ai/blueeagle-gateway?style=social)](https://github.com/blueeagle-ai/blueeagle-gateway)
[![Price](https://img.shields.io/badge/消耗倍率-0.09x-00C853?style=flat-square&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZD0iTTEyIDJDNi40OCAyIDIgNi40OCAyIDEyczQuNDggMTAgMTAgMTAgMTAtNC40OCAxMC0xMFMxNy41MiAyIDEyIDJ6bTEgMTVoLTJ2LTZoMnY2em0wLThoLTJWN2gydjJ6IiBmaWxsPSIjZmZmIi8+PC9zdmc+)](https://ahg.codes)
[![Ratio](https://img.shields.io/badge/充值比例-1:1-2962FF?style=flat-square)](https://ahg.codes)
[![Native](https://img.shields.io/badge/原生号池-100%25官方-FF6D00?style=flat-square)](https://ahg.codes)
[![API](https://img.shields.io/badge/API兼容-OpenAI-412991?style=flat-square&logo=openai)](https://ahg.codes)

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型

<p align="center">
  <strong>Unified API Gateway for Global Top-Tier AI Models</strong><br>
  <em>One-stop access to all mainstream AI models with extreme cost-efficiency</em>
</p>

[🌐 官方网站](https://ahg.codes) · [💰 立即充值](https://ahg.codes) · [🚀 免费测试](https://ahg.codes)

</div>

---

## 📖 简介 | Introduction

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个高性能、高可用的AI大模型统一API中转平台。我们致力于为全球开发者和企业提供**极致性价比**的AI模型接入服务，让您以**不到官方价格9%的成本**，享受100%原生官方的AI能力。

> 🎯 **核心承诺**：100%原生官方号池，无掺假、无共享账号、无二次中转。每一个请求都直接路由至官方服务器，确保数据安全与服务质量。

**BlueEagle AI Gateway** is a high-performance, highly available unified API gateway for AI large models. We provide global developers and enterprises with **extreme cost-efficiency** AI model access — enjoy 100% native official AI capabilities at **less than 9% of official pricing**.

---

## ✨ 核心优势 | Core Advantages

| 优势 | 说明 | 对您的价值 |
|------|------|----------|
| 💰 **0.09x 消耗倍率** | 仅为官方定价的9% | 成本直降91%，大幅降低AI应用运营成本 |
| ⚖️ **1:1 充值比例** | 充1元人民币 = 1美元官方额度 | 无汇率损失，透明公平的计费体系 |
| 🔒 **原生官方号池** | 100%官方账号，无掺假 | 数据安全有保障，响应质量与官方一致 |
| 🚀 **毫秒级故障切换** | 多账号智能负载均衡 | 99.99%可用性，业务永不中断 |
| 🆓 **注册即送测试额度** | 免费体验全量模型 | 零成本验证，满意后再充值 |
| 🔄 **OpenAI兼容接口** | 完全兼容OpenAI API规范 | 零代码迁移，现有项目无缝切换 |
| ♾️ **额度永久有效** | 不清零、不过期 | 一次充值，长期受用 |
| 📊 **按量计费** | 用多少付多少 | 无最低消费，灵活控制成本 |

---

## 📋 支持模型 | Supported Models

| 厂商 | 模型系列 | 状态 |
|------|---------|------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo 全系列 | ✅ 已上线 |
| **Anthropic** | Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Sonnet, Claude 3 Haiku 全系列 | ✅ 已上线 |
| **Google** | Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini Ultra 全系列 | ✅ 已上线 |
| **Antigravity** | Antigravity 全系列 | ✅ 已上线 |
| **DeepSeek** | DeepSeek-V2, DeepSeek-Coder 系列 | 🚧 即将上线 |
| **阿里巴巴** | 通义千问 Qwen 全系列 | 🚧 即将上线 |
| **Meta** | Llama 3 全系列 | 🚧 即将上线 |

> 💡 **提示**：所有模型均通过原生官方API直连，支持流式输出（Streaming）、函数调用（Function Calling）、多模态等完整功能。

---

## 🚀 快速开始 | Quick Start

### 1. 获取API Key

访问 [https://ahg.codes](https://ahg.codes) 注册账号，免费获取测试API Key。

### 2. 修改 Base URL

将您现有代码中的 `https://api.openai.com/v1` 替换为：

```
https://ahg.codes/v1
```

### 3. 开始调用

#### cURL 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello, BlueEagle!"}],
    "stream": true
  }'
```

#### Python 示例

```python
from openai import OpenAI

# 初始化客户端 — 只需修改 base_url
client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

# 发起对话
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "介绍一下蓝鹰AI网关的优势"}
    ],
    stream=True
)

# 流式输出
for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

#### Node.js 示例

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseUrl: 'https://ahg.codes/v1',
});

async function main() {
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [{ role: 'user', content: 'Hello, BlueEagle!' }],
    stream: true,
  });

  for await (const chunk of stream) {
    process.stdout.write(chunk.choices[0]?.delta?.content || '');
  }
}

main();
```

#### 多模型切换示例

```python
from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY", base_url="https://ahg.codes/v1")

# 同一套代码，切换不同厂商模型
models = ["gpt-4o", "claude-3-5-sonnet", "gemini-1.5-pro"]

for model in models:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Say hello"}]
    )
    print(f"[{model}] {response.choices[0].message.content}")
```

---

## 💰 充值与计费 | Pricing

### 计费规则

| 项目 | 说明 |
|------|------|
| **充值比例** | 1元人民币 = 1美元官方额度 |
| **消耗倍率** | 0.09x（官方价格的9%） |
| **计费方式** | 按量计费，用多少扣多少 |
| **额度有效期** | 永久有效，不清零、不过期 |
| **最低充值** | 无限制 |

### 成本对比示例

假设您每月消耗 **$100** 官方额度的API调用：

| 平台 | 实际成本 | 节省 |
|------|---------|------|
| 官方直购 | ¥730（按7.3汇率） | — |
| 蓝鹰AI网关 | **¥9**（$100 × 0.09） | **98.8%** |

> 📌 充值100元即可获得约 **$1111** 等值官方额度的实际使用量。

---

## ⚔️ 竞品对比 | Comparison

| 特性 | 蓝鹰AI网关 | 其他中转站A | 其他中转站B | 官方直购 |
|------|-----------|-----------|-----------|---------|
| 消耗倍率 | **0.09x** | 0.3x ~ 0.5x | 0.2x ~ 0.4x | 1.0x |
| 充值比例 | **1:1** | 1:0.8 | 1:0.9 | — |
| 原生号池 | ✅ 100%官方 | ⚠️ 部分共享 | ❌ 二次中转 | ✅ 官方 |
| 多账号负载 | ✅ 智能均衡 | ❌ 单账号 | ⚠️ 简单轮询 | — |
| 自动故障切换 | ✅ 毫秒级 | ❌ 手动切换 | ⚠️ 分钟级 | — |
| 额度有效期 | ♾️ 永久 | ⏰ 1年 | ⏰ 6个月 | — |
| 免费测试 | ✅ 注册即送 | ❌ 需充值 | ⚠️ 限时试用 | ❌ |
| OpenAI兼容 | ✅ 100% | ✅ 90% | ✅ 85% | ✅ 100% |

---

## 🏗️ 架构优势 | Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    您的应用 / Your App                     │
└─────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│              蓝鹰AI网关 / BlueEagle Gateway               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐  │
│  │ 智能路由引擎 │  │ 负载均衡器   │  │ 故障自动切换     │  │
│  │   Router    │  │   Load Bal  │  │  Failover       │  │
│  └─────────────┘  └─────────────┘  └─────────────────┘  │
└─────────────────────────────────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    ┌──────────┐   ┌──────────┐   ┌──────────┐
    │  OpenAI  │   │ Anthropic│   │  Google  │
    │  官方API  │   │  官方API  │   │  官方API  │
    └──────────┘   └──────────┘   └──────────┘
```

- **智能路由**：根据模型类型自动选择最优官方通道
- **多账号池**：每个厂商维护多个官方账号，避免单点瓶颈
- **健康检查**：实时监测各通道状态，异常自动隔离
- **零感知切换**：故障切换过程对用户完全透明

---

## 📞 联系与支持 | Support

| 渠道 | 链接/方式 |
|------|----------|
| 🌐 官方网站 | [https://ahg.codes](https://ahg.codes) |
| 💬 在线客服 | 官网右下角即时通讯 |
| 📧 邮件支持 | support@ahg.codes |
| 🐦 社区讨论 | [GitHub Discussions](../../discussions) |

---

## ⚠️ 免责声明 | Disclaimer

1. 蓝鹰AI网关仅作为API中转服务提供商，所有AI模型的知识产权归各自厂商所有。
2. 用户在使用过程中应遵守各AI厂商的使用条款和当地法律法规。
3. 我们不存储、不分析用户的API请求内容，仅做透明转发。
4. 服务可用性依赖于各官方API的稳定性，我们会尽力保障但不做绝对承诺。
5. 价格政策可能随市场情况调整，请以官网最新公示为准。

---

<div align="center">

**Made with ❤️ by BlueEagle Team**

[🌐 https://ahg.codes](https://ahg.codes)

</div>
