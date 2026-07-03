import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def task1():
    with lock1:
        print("Thread 1 acquired lock 1")
        time.sleep(1)  # Simulate some work
        
    if lock2.acquire(timeout=3):
        try:
            print("Thread 1 acquired lock 2")
        finally:
            lock2.release()    
        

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

# Use sequential locking to avoid deadlock. 
# In this example, thread 1 tries to acquire lock 2 with a timeout, 
# which prevents it from waiting indefinitely and allows it to release lock 1 if it cannot acquire lock 2. 
# This way, we can avoid the deadlock situation that occurred in the previous example.