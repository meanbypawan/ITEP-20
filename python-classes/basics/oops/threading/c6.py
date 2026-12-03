from threading import current_thread,Thread,Lock
import time
class Task:
    cl = Lock()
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
            Task.cl.acquire()
            for _ in range(5):
                print(f"{current_thread().name} executing m3()...")
                time.sleep(1)
            Task.cl.release()     
    def m4(self):
            Task.cl.acquire()
            for _ in range(5):
              print(f"{current_thread().name} executing m4()...")
              time.sleep(1)
            Task.cl.release()   
                
    
task = Task()
t1 = Thread(target=task.m1) # Intance Locking System
t2 = Thread(target=task.m2) # Intance Locking System
t3 = Thread(target=task.m3) # Class Level Locking System
t4 = Thread(target=task.m4) # Class Level Locking System
t1.name = "Thread T1"
t2.name = "Thread T2"
t3.name = "Thread T3"
t4.name = "Thread T4"

t1.start()
t2.start()
t3.start()
t4.start()