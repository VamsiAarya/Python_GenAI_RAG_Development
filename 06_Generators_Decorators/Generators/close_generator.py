def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"

def imported_chai():
    yield "Lemon Tea"
    yield "Matcha chai"

def full_menu():
    yield from local_chai()
    yield from imported_chai()


for chai in full_menu():
    print(chai)

def chai_stall():
    print("Waiting for the order: ")
    # order = yield 
    try:
        while True:
            order = yield 
            print(f"Ordered : {order}")

    except:
        print("Stall has been closed!")


stall = chai_stall()
next(stall)
stall.send("Mocha coffee")
stall.close()
