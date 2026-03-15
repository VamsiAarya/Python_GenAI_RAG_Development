from multiprocessing import Process
import time

def chop_vegetables():
    print("Chef: Vegetables are being chopped")
    time.sleep(3)
    print("Chef: Vegetables are chopped")

def prepare_rice():
    print("Chef: Rice is being prepared")
    time.sleep(3)
    print("Chef: Rice is prepared")

def prepare_sauce():
    print("Chef: Sauce is being prepared")
    time.sleep(3)
    print("Chef: Sauce is prepared")

if __name__ == "__main__":
    p1 = Process(target=chop_vegetables)
    p2 = Process(target=prepare_rice)
    p3 = Process(target=prepare_sauce)

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    print("All the tasks are completed")