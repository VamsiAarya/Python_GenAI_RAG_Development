def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero!")
    else:
        print(f"Idhe result:{result}")
    finally:
        print("divide chesam le..!")


divide(10, 2)
divide(10, 0)