import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def task1():
    with lock1:
        print("Thread 1 acquired lock 1")
        time.sleep(1)  # Simulate some work
        
        with lock2:
            print("Thread 1 acquired lock 2")

def task2():
    with lock2:
        print("Thread 2 acquired lock 2")
        time.sleep(1)  # Simulate some work
        with lock1:
            print("Thread 2 acquired lock 1")
        


thread1 = threading.Thread(target=task1)
thread2 = threading.Thread(target=task2)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

# thread 1 and thread 2 will deadlock because they are each waiting for the other to release a lock.