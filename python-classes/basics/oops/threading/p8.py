from threading import Thread,current_thread
import time
def task(lucky_number):
    for _ in range(5):
      print(f"Hello....{lucky_number}  : {current_thread().name}")
      time.sleep(1)

t1 = Thread(target=task,args=[7])    
t2 = Thread(target=task,args=[3])

t1.name="T1 "
t2.name="T2 "
t1.start()
t2.start()