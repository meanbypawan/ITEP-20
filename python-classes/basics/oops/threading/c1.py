from threading import current_thread,Thread,Lock
import time
class Task:
    def __init__(self):
        self.lock = Lock()
    def m1(self):
        self.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} executing m1()...")
            time.sleep(1) 
        #self.lock.release()

task = Task()
t1 = Thread(target=task.m1)
t2 = Thread(target=task.m1)

t1.name = "Thread T1"
t2.name = "Thread T2"

t1.start()
t2.start()