from multiprocessing.managers import BaseManager
from queue import Queue

task_queue = Queue()
result_queue = Queue()


def get_task_queue():
    return task_queue


def get_result_queue():
    return result_queue


class QueueManager(BaseManager):
    pass


class QueueClient:
    def __init__(self):
        QueueManager.register("task_queue")
        QueueManager.register("result_queue")
        self.manager = QueueManager(address=("localhost", 50000), authkey=b"secret")
        self.manager.connect()
        self.tasks = self.manager.task_queue()
        self.results = self.manager.result_queue()

    def task_queue(self):
        return self.tasks

    def result_queue(self):
        return self.results


def main():
    QueueManager.register("task_queue", callable=get_task_queue)
    QueueManager.register("result_queue", callable=get_result_queue)
    manager = QueueManager(address=("localhost", 50000), authkey=b"secret")
    server = manager.get_server()
    print("Manager started")
    server.serve_forever()


if __name__ == "__main__":
    main()
