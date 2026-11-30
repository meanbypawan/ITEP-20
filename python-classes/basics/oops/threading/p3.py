from threading import Thread,current_thread
import time
class Test(Thread):
    def run(self):
        for _ in range(5):
            print(f"Hello...{current_thread().name}")
            time.sleep(1)

t1 = Test()
t2 = Test()
t1.name = "First Thread "
t2.name = "Second Thread "
t1.start() # 
t2.start()
