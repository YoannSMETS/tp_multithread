from multiprocessing import Queue
from multiprocessing.managers import BaseManager


class QueueManager(BaseManager):
    pass


class QueueClient:
    def __init__(self):
        self.task_queue = Queue()
        self.result_queue = Queue()

    def get_task_queue(self):
        return self.task_queue

    def get_result_queue(self):
        return self.result_queue


QueueManager.register("QueueClient", QueueClient)


def main():

    manager = QueueManager(address=("", 50000), authkey=b"secret")

    server = manager.get_server()

    print("Manager started")
    server.serve_forever()


if __name__ == "__main__":
    main()
