from threading import Thread,current_thread,Lock
import time
class Task:
    def __init__(self):
        self.lock = Lock()

    def consuming_data(self):
        self.lock.acquire()
        print(f"{current_thread().name } got lock and waiting..")
        self.lock.release()
        time.sleep(10)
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
consumer1 = Thread(target=task.consuming_data)
consumer2 = Thread(target=task.consuming_data)
consumer3 = Thread(target=task.consuming_data)


producer.name = "Producer"
consumer1.name = "Consumer-1"
consumer2.name = "Consumer-2"
consumer3.name = "Consumer-3"

consumer1.start()
consumer2.start()
consumer3.start()
consumer3.join(2)
producer.start()