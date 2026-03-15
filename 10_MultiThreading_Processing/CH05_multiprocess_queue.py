from multiprocessing import Process, Queue
import time

def make_chai(queue):
    print("Making chai...")
    time.sleep(2)
    queue.put("Yes")

def serve_chai(queue):
    print("Serving chai...")

    msg = queue.get()

    if(msg== "Yes"):
        print(msg)
        time.sleep(3)
        queue.put("Served..")
        

if __name__ == "__main__":
    queue = Queue()

    p1 = Process(target=make_chai, args=(queue,))
    p2 = Process(target=serve_chai, args=(queue,))
    
    p1.start()
    p2.start()
    p1.join()
    p2.join()

    print(queue.get())

    print("All the tasks are completed")