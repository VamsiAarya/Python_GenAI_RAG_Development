words = ["apple", "banana", "orange", "grape", "umbrella", "Ice", "egg", "", "   "]

voweled_words = [ word for word in words if len(word.strip()) >0 and word[0].lower() in "aeiou" ]

print(voweled_words)
