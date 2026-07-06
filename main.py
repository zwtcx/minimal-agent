# main.py
import logging
from session_manager import SessionManager
from agent import call_llm, parse_and_execute

logging.basicConfig(filename='agent.log', level=logging.INFO, format='%(asctime)s - %(message)s')

def main():
    session_mgr = SessionManager()
    current_session_id = None

    print("🤖 Agent 已启动")
    print("命令：/new, /list, /switch <id>, /bye")

    while True:
        if current_session_id is None:
            cmd = input("\n📌 请创建新会话（输入 /new）或输入 /bye 退出：")
            if cmd == "/new":
                current_session_id = session_mgr.create_session()
                print(f"✅ 新会话创建成功！Session ID: {current_session_id}")
            elif cmd == "/bye":
                print("👋 再见！")
                break
            else:
                print("⚠️ 请先输入 /new 创建会话")
            continue

        user_input = input(f"\n[{current_session_id}] 你：")

        if user_input == "/bye":
            print("👋 再见！")
            break

        if user_input == "/list":
            sessions = session_mgr.list_sessions()
            print(f"📋 当前所有会话：{sessions}")
            continue

        if user_input.startswith("/switch"):
            parts = user_input.split()
            if len(parts) > 1:
                new_id = parts[1]
                if session_mgr.get_session(new_id):
                    current_session_id = new_id
                    print(f"✅ 切换到会话：{new_id}")
                else:
                    print(f"❌ 会话 {new_id} 不存在")
            else:
                print("⚠️ 用法：/switch <session_id>")
            continue

        if user_input.startswith("/new"):
            current_session_id = session_mgr.create_session()
            print(f"✅ 新会话创建成功！Session ID: {current_session_id}")
            continue

        history = session_mgr.get_history(current_session_id)
        ai_response = call_llm(user_input, history)

        session_mgr.add_message(current_session_id, "user", user_input)

        final_answer = parse_and_execute(ai_response)

        session_mgr.add_message(current_session_id, "assistant", final_answer)
        logging.info(f"用户：{user_input} | AI：{final_answer}")
        print(f"🤖 {final_answer}")

if __name__ == "__main__":
    main()