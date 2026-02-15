names = ["sam", "alex", "jo", "taylor", "BOB", "mia", "sophia"]

upped = [ word.title() for word in names if len(word) >3]

print(upped)