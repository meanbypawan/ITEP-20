from threading import Thread
import time
class First(Thread):
   def run(self):
      for _ in range(5):
         print("Cheeeku...")
         time.sleep(0.7)

class Second(Thread):
   def run(self):
      for _ in range(5):
         print("Peeku...")
         time.sleep(1.3)

t1 = First()  
t2 = Second() # New/Born State

t1.start() # run() --> First
t2.start() # run()  --> Second