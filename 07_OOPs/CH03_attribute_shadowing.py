
class Chai:
    temperature = "hot"
    strength = "Strong"


masala_chai = Chai()

print("Masala temp:", masala_chai.temperature)
print("Masala strength: ", masala_chai.strength)

masala_chai.cup = 'small'
masala_chai.temperature = 'luke warm'

print("After changing Masala temp:", masala_chai.temperature)
print("Masala chai size: ", masala_chai.cup)

del masala_chai.temperature

#attribute is present in class, so even after delete operation, it fallsback to original value
print ("After delete Masala temp: ", masala_chai.temperature)

del masala_chai.cup

# cup attribute is injected by us, not present in class, so error is thrown if accessed after deletion
print("After delete cup size: ", masala_chai.cup)