# test_agent.py
from tools import calculator, weather, add_todo, list_todo, delete_todo

def test_calculator():
    assert calculator("3+5") == "计算结果：8"
    assert calculator("10/2") == "计算结果：5.0"
    print("✅ 计算器测试通过")

def test_weather():
    result = weather("北京")
    assert "晴天" in result
    result = weather("上海")
    assert "多云" in result
    print("✅ 天气测试通过")

def test_todo():
    # 清理可能存在的旧数据
    global todo_list
    from tools import todo_list
    todo_list["default"] = []
    
    add_todo("default", "买牛奶")
    assert len(todo_list["default"]) == 1
    assert todo_list["default"][0] == "买牛奶"
    
    add_todo("default", "写作业")
    assert len(todo_list["default"]) == 2
    
    list_result = list_todo("default")
    assert "买牛奶" in list_result
    assert "写作业" in list_result
    
    delete_todo("default", 1)
    assert len(todo_list["default"]) == 1
    assert todo_list["default"][0] == "写作业"
    print("✅ 待办测试通过")

if __name__ == "__main__":
    test_calculator()
    test_weather()
    test_todo()
    print("🎉 所有测试通过！")