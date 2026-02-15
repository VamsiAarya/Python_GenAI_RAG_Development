
# if we want to do some task before a function execution, without changing the existing function, add a wrapper function

def add_toppings(func):
    def wrapper():
        print("Added toppings")
        func()
    
    return wrapper


@add_toppings
def order_icecream():
    print("Ordered ice cream")

order_icecream()

# why wrapper ?
# if there is no wrapper function defined..even without calling order_icecream() because of the decorator program, calls the function
# by default.


