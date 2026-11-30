from threading import Thread
import time
class First(Thread):
   def run(self):
      for _ in range(5):
         print("First Thread...")
         time.sleep(1.5)

class Second(Thread):
   def run(self):
      for _ in range(5):
         print("Second Thread...")
         time.sleep(1.5)

for _ in range(5):
   print("Main Thread")
   time.sleep(1.5)

t1 = First()  
t2 = Second() # New/Born State

t1.run() # run() --> First
t2.run() # run()  --> Second