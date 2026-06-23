#!/bin/bash
# ============================================
# 蓝鹰AI网关 - cURL调用示例
# BlueEagle AI Gateway - cURL Usage Examples
#
# 文档: https://ahg.codes
# ============================================

API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"

echo "========================================"
echo "蓝鹰AI网关 - cURL示例"
echo "========================================"

# 1. 基础对话
echo -e "\n>>> 基础对话示例"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello, BlueEagle!"}]
  }' | jq -r '.choices[0].message.content'

# 2. 流式输出
echo -e "\n>>> 流式输出示例"
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "讲一个关于蓝鹰的故事"}],
    "stream": true
  }'

# 3. 多模型对比
echo -e "\n>>> 多模型对比"
for model in "gpt-4o" "claude-3-5-sonnet" "gemini-1.5-pro"; do
  echo -e "\n[$model]"
  curl -s "$BASE_URL/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $API_KEY" \
    -d "{
      \"model\": \"$model\",
      \"messages\": [{\"role\": \"user\", \"content\": \"用一句话介绍自己\"}]
    }" | jq -r '.choices[0].message.content'
done

# 4. 获取模型列表
echo -e "\n>>> 支持的模型列表"
curl -s "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY" | jq '.data[].id'
