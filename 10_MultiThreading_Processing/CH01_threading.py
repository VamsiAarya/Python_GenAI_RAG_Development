import threading
import time


def take_order():
    print("Taking the order from the customer")
    time.sleep(2)
    print("Order Taken for the customer")


def prepare_order():
    print("Preparing the order for the customer")
    time.sleep(3)
    print("Order Prepared for the customer & ready to serve")

def serve_order():
    print("Bringing the order to the customer")
    time.sleep(3)
    print("Order Served to the customer")


take_order_thread = threading.Thread(target=take_order)
prepare_order_thread = threading.Thread(target=prepare_order)
serve_order_thread = threading.Thread(target=serve_order)

#starting the threads
take_order_thread.start()
prepare_order_thread.start()
serve_order_thread.start()

#waiting for the threads to complete and return
take_order_thread.join()
prepare_order_thread.join()
serve_order_thread.join()

print("All the orders are served")
