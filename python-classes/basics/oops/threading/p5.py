from threading import Thread
import time
data = [1,2,3,4,5]

class Square(Thread):
    def run(self):
        result = []
        print("Calculating Square....")
        for element in data:
            time.sleep(1)
            result.append(element * element)
        print(f"Square : {result}")    

class Cube(Thread):
    def run(self):
        result = []
        print("Calculating Cube.....")
        for element in data:
            time.sleep(1)
            result.append(element ** 3)
        print(f"Cube : {result}")

t1 = Square()
t2 = Cube()

t1.start()
t2.start()