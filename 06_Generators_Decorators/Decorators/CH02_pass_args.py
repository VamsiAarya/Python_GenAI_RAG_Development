from functools import wraps 

def add_toppings(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Added toppings")
        func(*args, **kwargs)
    
    return wrapper


@add_toppings
def order_icecream(flavor):
    print(f"Here is your ordered {flavor} ice cream")


flavor = input("What flavoured ice cream do you want to order ?: ")
order_icecream(flavor)