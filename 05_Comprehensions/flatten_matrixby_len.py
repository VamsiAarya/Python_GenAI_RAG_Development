words_list = [
    ["hi", "there", "apple"],
    ["sun", "plants", "tree"],
    ["python", "code"]
]

words = [word for row in words_list for word in row if len(word)>=5]

print(words)