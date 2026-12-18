import json
from pathlib import Path


class TodoStore:
    def __init__(self, path: Path):
        self.path = Path(path)

    def load(self) -> list[dict]:
        if not self.path.exists():
            return []
        return json.loads(self.path.read_text(encoding="utf-8"))

    def save(self, tasks: list[dict]) -> None:
        self.path.write_text(
            json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def add(self, title: str) -> dict:
        tasks = self.load()
        next_id = max((t["id"] for t in tasks), default=0) + 1
        task = {"id": next_id, "title": title, "done": False}
        tasks.append(task)
        self.save(tasks)
        return task

    def complete(self, task_id: int) -> dict:
        tasks = self.load()
        task = self._find(tasks, task_id)
        task["done"] = True
        self.save(tasks)
        return task

    def remove(self, task_id: int) -> dict:
        tasks = self.load()
        task = self._find(tasks, task_id)
        tasks.remove(task)
        self.save(tasks)
        return task

    @staticmethod
    def _find(tasks: list[dict], task_id: int) -> dict:
        for task in tasks:
            if task["id"] == task_id:
                return task
        raise KeyError(f"Aufgabe {task_id} nicht gefunden")
