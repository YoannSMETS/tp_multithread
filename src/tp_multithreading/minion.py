from queue import Empty

from manager import QueueClient


class Minion(QueueClient):
    def __init__(self):
        super().__init__()

        while True:
            try:
                self.task = self.task_queue.get()
            except Empty:
                print("Minion - job fini")
                break
            self.task.work()
            self.result_queue.put(self.task)
        print("Minion - job done")


if __name__ == "__main__":
    minion = Minion()
