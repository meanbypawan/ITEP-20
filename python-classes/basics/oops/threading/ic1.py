from threading import Thread,current_thread,Lock
import time
class Task:
    def __init__(self):
        self.lock = Lock()

    def consuming_data(self):
        self.lock.acquire()
        print(f"{current_thread().name } got lock and waiting..")
        self.lock.release()
        time.sleep(5)
        self.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} consuming data....")
            time.sleep(2)
        self.lock.release()

    def producing_data(self):
        self.lock.acquire()
        print(f"{current_thread().name} got lock and producing data..")
        for _ in range(5):
            print(f"{current_thread().name} producing data..")
            time.sleep(2)
        print("Data produced..")
        self.lock.release()    

task = Task()
producer = Thread(target=task.producing_data)
consumer = Thread(target=task.consuming_data)

producer.name = "Producer"
consumer.name = "Consumer"

consumer.start()
consumer.join(1)
producer.start()