# agent.py
import requests
import json
from config import API_KEY, MODEL, BASE_URL
from tools import TOOLS, calculator, weather, add_todo, list_todo, delete_todo

def call_llm(user_input, history):
    system_prompt = f"""
你是智能助手，可以使用以下工具：
{json.dumps(TOOLS, ensure_ascii=False, indent=2)}

你的每次回复必须严格按以下 JSON 格式返回：

如果需要调用工具：
{{"thought": "你分析用户需求的思考过程", "tool": "工具名", "args": {{"参数名": "参数值"}}}}

如果不需要调用工具：
{{"thought": "你分析用户需求的思考过程", "answer": "你的回复内容"}}

规则：
1. calculator 的参数是 expression，例如 {{"expression": "3+5"}}
2. weather 的参数是 city，例如 {{"city": "北京"}}
3. todo 的参数是 action（add/list/delete），add 时需要 task，delete 时需要 index
4. 只返回 JSON，不要包含其他文字
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_input})

    data = {
        "model": MODEL,
        "input": {"messages": messages},
        "parameters": {"result_format": "message"}
    }

    response = requests.post(BASE_URL, headers=headers, json=data)
    result = response.json()
    return result["output"]["choices"][0]["message"]["content"]

def execute_tool(tool_name, args):
    if tool_name == "calculator":
        return calculator(args["expression"])
    elif tool_name == "weather":
        return weather(args["city"])
    elif tool_name == "todo":
        action = args.get("action")
        if action == "add":
            return add_todo("default", args["task"])
        elif action == "list":
            return list_todo("default")
        elif action == "delete":
            return delete_todo("default", args["index"])
        else:
            return "未知的 todo 操作"
    else:
        return f"未知工具：{tool_name}"

def parse_and_execute(ai_response):
    try:
        command = json.loads(ai_response)
        if "thought" in command:
            print(f"🧠 思考过程：{command['thought']}")
        if "tool" in command and "args" in command:
            print(f"🔧 调用工具：{command['tool']}，参数：{command['args']}")
            result = execute_tool(command["tool"], command["args"])
            return result
        if "answer" in command:
            return command["answer"]
        return ai_response
    except json.JSONDecodeError:
        return ai_response