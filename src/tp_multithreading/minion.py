from queue import Empty

from manager import QueueClient


class Minion(QueueClient):
    def __init__(self):
        super().__init__()
        
        while True:
            self.task = self.task_queue().get()
            self.task.work()
            self.result_queue().put(self.task)
            print(f"Minion - tâche {self.task.identifier} finie")
        print("Minion - travail terminé")


if __name__ == "__main__":
    minion = Minion()
