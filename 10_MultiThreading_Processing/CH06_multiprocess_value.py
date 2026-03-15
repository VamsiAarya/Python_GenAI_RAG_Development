from multiprocessing import Process, Value
import time

def increment(counter):
    with counter.get_lock():
        for _ in range(100000):
            counter.value += 1

if __name__ == "__main__":    
    counter = Value('i', 0)
    p1 = Process(target=increment, args=(counter,))
    p2 = Process(target=increment, args=(counter,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print(f"Counter: {counter.value}")