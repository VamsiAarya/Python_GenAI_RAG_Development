def refil_count():
    count =1
    
    while True:
        yield f"Refill #{count}"
        count += 1


user1 = refil_count()
user2 = refil_count()

print(next(user1))
print(next(user1))
print(next(user1))

print(next(user2))