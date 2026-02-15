total_small_cups = int(input("Number of small cups : "))
total_medium_cups = int(input("Number of medium cups: "))
total_large_cups = int(input("Number of large cups: "))

price_small_cup = 10
price_medium_cup = 15
price_large_cup = 20

if total_small_cups > 0 :
    print("Price of small cup is 10 rupees")

if total_medium_cups > 0:
    print("Price of medium cup is 15 rupees")

if total_large_cups > 0:
    print("Price of large cup is 20 rupees")

total_price = (price_small_cup * total_small_cups) + (price_medium_cup * total_medium_cups) + (price_large_cup * total_large_cups)

print (f"Total bill : {total_price}")