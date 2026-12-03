from threading import current_thread,Thread,Lock
import time
class Task:
    lock = Lock() # class Variable    
    def m1(self):
        Task.lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} executing m1()...")
            time.sleep(1) 
        Task.lock.release()

task1 = Task()
task2 = Task()
t1 = Thread(target=task1.m1)
t2 = Thread(target=task2.m1)

t1.name = "Thread T1"
t2.name = "Thread T2"

t1.start()
t2.start()