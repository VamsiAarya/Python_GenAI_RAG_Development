def order():
    print("Waiting for the order: ")
    order = yield

    while True:
        print(f"Ordered {order}") 
        order = yield;

myOrder = order()

next(myOrder)
myOrder.send("Masala Chai")
myOrder.send("Idly")