import tiktoken

str = "Hello, my name is vamsi krishna, this is a test string to demonstrate tokenization and detokenization using tiktoken library."

# Tokenize the string
encoding = tiktoken.encoding_for_model("gpt-4o")
tokens = encoding.encode(str)
print("Tokens:", tokens)

# Detokenize the tokens back to string
detokenized_str = encoding.decode(tokens)   
print("Detokenized String:", detokenized_str)
