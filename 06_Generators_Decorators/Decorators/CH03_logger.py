from functools import wraps

def chai_logger(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"🚀 Recieved your order")
        func(*args, **kwargs)
        print(f"✅ Executed : {func.__name__}")

    return wrapper


@chai_logger
def order_chai(type, milk):
    print(f"Here is your {type} chai {'with' if milk.lower() == 'yes' else 'without'} milk")


order_chai("Masala", "No")

