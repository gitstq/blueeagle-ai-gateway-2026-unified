"""
蓝鹰AI网关 - Python调用示例
BlueEagle AI Gateway - Python Usage Examples

依赖安装:
    pip install openai

文档: https://ahg.codes
"""

from openai import OpenAI

# ============================================
# 配置区域 - 修改为您的API Key
# ============================================
API_KEY = "YOUR_API_KEY"
BASE_URL = "https://ahg.codes/v1"

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


def chat_completion():
    """基础对话示例"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello, BlueEagle!"}
        ]
    )
    print(response.choices[0].message.content)


def stream_chat():
    """流式输出示例"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "讲一个关于蓝鹰的故事"}],
        stream=True
    )
    for chunk in response:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="")
    print()


def multi_model_switch():
    """多模型切换示例"""
    models = ["gpt-4o", "claude-3-5-sonnet", "gemini-1.5-pro"]
    for model in models:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "用一句话介绍自己"}]
        )
        print(f"[{model}] {response.choices[0].message.content}\n")


def function_calling():
    """函数调用示例"""
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "获取指定城市的天气",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {"type": "string", "description": "城市名称"}
                    },
                    "required": ["city"]
                }
            }
        }
    ]
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "北京今天天气怎么样？"}],
        tools=tools
    )
    print(response.choices[0].message)


if __name__ == "__main__":
    print("=" * 50)
    print("蓝鹰AI网关 - Python示例")
    print("=" * 50)
    stream_chat()
