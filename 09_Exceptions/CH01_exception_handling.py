
# def divide(a,b):
#     return a/b

def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError as e:
        print("Rey Error raa:", e)

print(divide(10,2))
print(divide(10,0))
