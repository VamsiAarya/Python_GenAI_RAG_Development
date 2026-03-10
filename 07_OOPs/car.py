

class Car:
    def __init__(self, model, year, color, price):
        self.model = model
        self.year = year
        self.color = color
        self.price = price
    
    def drive(self):
        print(f"you are driving {self.model} which costs {self.price}")
    
    def stop(self):
        print(f"you stopped the car")



