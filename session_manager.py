# session_manager.py
import uuid
from datetime import datetime

class SessionManager:
    def __init__(self):
        self.sessions = {}
        self.max_history = 10

    def create_session(self):
        session_id = str(uuid.uuid4())[:8]
        self.sessions[session_id] = {
            "history": [],
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        return session_id

    def get_session(self, session_id):
        return self.sessions.get(session_id, None)

    def add_message(self, session_id, role, content):
        session = self.get_session(session_id)
        if session:
            session["history"].append({"role": role, "content": content})
            if len(session["history"]) > self.max_history:
                session["history"].pop(0)
            return True
        return False

    def get_history(self, session_id):
        session = self.get_session(session_id)
        if session:
            return session["history"]
        return []

    def list_sessions(self):
        return list(self.sessions.keys())