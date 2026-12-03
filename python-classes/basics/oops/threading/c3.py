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
        self.lock.release()
    
    def m2(self):
            self.lock.acquire()
            for _ in range(5):
                print(f"{current_thread().name} executing m2()...")
                time.sleep(1) 
            self.lock.release()
    def m3(self):
            for _ in range(5):
                print(f"{current_thread().name} executing m3()...")
                time.sleep(1.5) 
            
    
task = Task()
t1 = Thread(target=task.m1) # Locking System
t2 = Thread(target=task.m2) # Locking System
t3 = Thread(target=task.m3) 

t1.name = "Thread T1"
t2.name = "Thread T2"
t3.name = "Thread T3"

t1.start()
t2.start()
t3.start()