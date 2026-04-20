import json
import os
from dotenv import load_dotenv
import dashscope
from dashscope import Generation

load_dotenv()


def parse_player_input(user_input):
    system_prompt = """你是一个游戏指令解析引擎。你的任务是将玩家的自然语言输入转化为机器可读的 JSON 格式。
请严格遵守以下规则：
1. 允许解析的动作 (action) 只能是以下几个词之一：["pick", "look", "use", "move", "unknown"]
2. 解析的目标 (target) 必须使用英文
3. 请直接输出 JSON 格式，绝对不要包含任何 markdown 标记（如 ```json ），也不要输出任何额外的解释性文字。

正确输出示例：
{"action": "pick", "target": "book"}"""

    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_input}
    ]

    response = Generation.call(
        # api_key="",
        model='qwen-flash',
        messages=messages,
        result_format='message'
    )

    if response.status_code == 200:
        return response.output.choices[0].message.content
    else:
        return None


def main():
    # 模拟从 Excel 或数据库中读取到的一批数据
    player_inputs = [
        "我想拿起桌子上的那本书",
        "往北边走两步",
        "用钥匙开一下这扇门",
        "仔细观察一下墙上的壁画",
        "阿巴阿巴阿巴"  # 模拟无意义的乱码输入
    ]

    print("=== 开始批量处理玩家指令 ===\n")

    for text in player_inputs:
        print(f"玩家输入: {text}")

        # 1. 调用大模型获取结果
        llm_result = parse_player_input(text)

        if llm_result:
            try:
                # 2. 将大模型返回的字符串解析为 Python 字典
                # 这一步非常关键，它将文本真正转化为了代码可以操作的数据结构
                parsed_data = json.loads(llm_result)

                # 3. 提取具体的字段
                action = parsed_data.get("action", "unknown")
                target = parsed_data.get("target", "none")

                print(f"解析成功 -> 动作: [{action}], 目标: [{target}]\n")
            except json.JSONDecodeError:
                # 如果大模型没有遵守规则，返回了非 JSON 格式的废话，这里可以防止程序崩溃
                print(f"解析失败 -> 模型返回了非标准的 JSON: {llm_result}\n")
        else:
            print("调用失败 -> 网络或 API 异常\n")

    print("=== 批量处理完成 ===")


if __name__ == '__main__':
    main()
