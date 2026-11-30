from threading import Thread,current_thread
class Test(Thread):
    def run(self):
        for _ in range(5):
            print(f"Hello...{current_thread().name}")

t1 = Test()
t2 = Test()
t1.name = "First Thread "
t2.name = "Second Thread "
t1.start() # 
t2.start()

for _ in range(5):
    print(f"{current_thread().name}") # main