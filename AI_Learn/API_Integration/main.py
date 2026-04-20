import os
from dotenv import load_dotenv
import dashscope
from dashscope import Generation

# 1. 加载环境变量
# 这行代码会自动寻找项目目录下的 .env 文件，并将其内容加载到系统的临时环境变量中
load_dotenv()


# api_key = os.getenv("DASHSCOPE_API_KEY")
# print(f"【调试信息】当前读取到的 API Key 是: {api_key}")

# DashScope SDK 在运行时会自动去系统的环境变量中寻找名为 DASHSCOPE_API_KEY 的值，
# 所以我们不需要在代码里明文写出 Key，保证了代码的安全性。
# API配置文档：https://help.aliyun.com/zh/model-studio/first-api-call-to-qwen

def main():
    # 此处使用 DashScope Python SDK   参考文档：https://help.aliyun.com/zh/model-studio/first-api-call-to-qwen
    # 2. 构造输入消息 (Prompt)
    system_prompt = """你是一个游戏指令解析引擎。你的任务是将玩家的自然语言输入转化为机器可读的 JSON 格式。
    请严格遵守以下规则：
    1. 允许解析的动作 (action) 只能是以下几个词之一：["pick", "look", "use", "move", "unknown"]
    2. 请直接输出 JSON 格式，绝对不要包含任何 markdown 标记（如 ```json ），也不要输出任何额外的解释性文字。

    正确输出示例：
    {"action": "pick", "target": "book"}"""

    # 大模型的交互基于“角色(role)”和“内容(content)”。
    # - system: 用于设定模型的身份、背景或全局规则。
    # - user: 代表用户的实际输入指令。
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': '我想拿起桌子上的那本书'}
    ]

    print("正在与大模型建立连接并发送指令，请稍候...")

    # 3. 发起 API 调用
    response = Generation.call(
        # 若没有配置环境变量，用阿里云百炼API Key将下行替换为：api_key = "sk-xxx",
        # api_key="",
        model='qwen-flash',  # 指定使用的模型版本   模型文档：https://help.aliyun.com/zh/model-studio/models
        messages=messages,  # 传入我们构造好的消息列表
        result_format='message'  # 要求返回现代对话格式的结构
    )

    # 4. 处理响应状态码
    # 就像处理普通函数的错误码一样，HTTP 200 代表请求成功
    if response.status_code == 200:
        print("\n=== 调用成功！大模型的回复如下 ===")
        # 剥开外层的包装，提取出模型最终生成的文本内容
        result_text = response.output.choices[0].message.content
        print(result_text)
    else:
        print(f"HTTP返回码：{response.status_code}")
        print(f"错误码：{response.code}")
        print(f"错误信息：{response.message}")
        # print("请参考文档：https://help.aliyun.com/model-studio/developer-reference/error-code")


if __name__ == '__main__':
    main()
