from threading import Thread
import time
class First(Thread):
   def run(self):
      for _ in range(5):
         print("First Thread T1...")
         time.sleep(2)

class Second(Thread):
   def run(self):
      for _ in range(5):
         print("Second Thread T2...")
         time.sleep(1.5)

class Third(Thread):
   def run(self):
      for _ in range(5):
         print("Third Thread T3...")
         time.sleep(1.1)

t1 = First()  # main
t2 = Second() # main
t3 = Third() # main
t1.start() # main
print(f"t1 : {t1.is_alive()}")
t1.join(timeout=6) # main stopped
print(f"t1 : {t1.is_alive()}") # main resume
t2.start() 
t3.start()