# tools.py

# ===== 工具函数 =====

def calculator(expression):
    try:
        result = eval(expression)
        return f"计算结果：{result}"
    except Exception as e:
        return f"计算错误：{e}"

def weather(city):
    weather_data = {
        "北京": "晴天，28度",
        "上海": "多云，26度",
        "深圳": "阵雨，30度"
    }
    return weather_data.get(city, f"{city}：暂无天气数据")

# todo 数据存储
todo_list = {}

def add_todo(user_id, task):
    if user_id not in todo_list:
        todo_list[user_id] = []
    todo_list[user_id].append(task)
    return f"已添加待办：{task}"

def list_todo(user_id):
    tasks = todo_list.get(user_id, [])
    if not tasks:
        return "暂无待办事项"
    result = "📋 你的待办列表：\n"
    for i, task in enumerate(tasks, 1):
        result += f"  {i}. {task}\n"
    return result

def delete_todo(user_id, index):
    tasks = todo_list.get(user_id, [])
    if not tasks:
        return "暂无待办事项"
    try:
        deleted = tasks.pop(index - 1)
        return f"已删除：{deleted}"
    except IndexError:
        return f"序号 {index} 不存在"


# ===== 工具注册表 =====

TOOLS = [
    {
        "name": "calculator",
        "description": "做数学计算",
        "parameters": {"expression": "要计算的算式"}
    },
    {
        "name": "weather",
        "description": "查询城市天气",
        "parameters": {"city": "城市名称"}
    },
    {
        "name": "todo",
        "description": "管理待办事项。支持添加、查看、删除",
        "parameters": {
            "action": "add 或 list 或 delete",
            "task": "待办内容（action 为 add 时需要）",
            "index": "序号（action 为 delete 时需要）"
        }
    }
]