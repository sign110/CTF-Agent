class Task:
    VALID_STATUSES = (
        "created",
        "analyzing",
        "planning",
        "solving",
        "observing",
        "finished",
        "failed",
    )

    ALLOWED_TRANSITIONS = {
        "created": {"analyzing", "failed"},
        "analyzing": {"planning", "failed"},
        "planning": {"solving", "failed"},
        "solving": {"observing", "finished", "failed"},
        "observing": {"planning", "solving", "finished", "failed"},
        "finished": set(),
        "failed": set(),
    }

    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.status = "created"
        self.history = []
        self.result = None

    def transition_to(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError(f"无效状态: {new_status}")

        if new_status == self.status:
            return

        allowed = self.ALLOWED_TRANSITIONS[self.status]
        if new_status not in allowed:
            raise ValueError(f"不允许从 {self.status} 切换到 {new_status}")

        self.status = new_status
        self.add_history(f"状态切换: {new_status}")

    def add_history(self, message):
        self.history.append(message)

    def set_result(self, result):
        self.result = result
