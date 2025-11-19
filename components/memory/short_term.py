class ShortTermMemory:
    """
    Stores conversation history for the active session.
    This module is optional and does not affect the main RAG pipeline.
    """
    def __init__(self):
        self.history = []

    def add(self, user_msg, assistant_msg):
        self.history.append({"user": user_msg, "assistant": assistant_msg})

    def get(self):
        return self.history

    def clear(self):
        self.history = []
