from threading import Thread

class First(Thread):
   def run(self):
      for _ in range(5):
         print("Cheeeku...")

class Second(Thread):
   def run(self):
      for _ in range(5):
         print("Peeku...")

t1 = First()  
t2 = Second() # New/Born State

t1.start() # run() --> First
t2.start() # run()  --> Second