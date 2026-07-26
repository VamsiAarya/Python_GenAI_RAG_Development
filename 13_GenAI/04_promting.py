from google import genai
from google.genai import types
import json

client = genai.Client(api_key="<>")


system_rules = """
You are a helpful assistant that translates natural language into Python code.
Rules:
- Always provide the response in a json format with a key "code" and the value being the code snippet. Ouptut Json Stucture is provided below.
- Only answer the questions that are related to Python code generation. else responsd with "I am sorry, I can only help with Python code generation."

Ouptut Json Structure:
{
 "code": "<Python code snippet>",
 "is_coding_question": <true/false>
}

Examples:

Question: How do I create a function in Python that adds two numbers?
Response:
{
"code": "def add_numbers(a, b):\n    return a + b",
"is_coding_question": true
}

Question: Explain the pythogorean theorem.
Response:
{
"code": "I am sorry, I can only help with Python code generation.",
"is_coding_question": false
}

Question: How do I create a recursive function in Python to calculate the factorial of a number?
Response:
{
"code": "def factorial(n):\n    if n == 0:\n        return 1\n    else:\n        return n * factorial(n-1)",
"is_coding_question": true
}
"""

config = types.GenerateContentConfig(
    system_instruction=system_rules,
    temperature=0.2
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents= "Hi, My name is Vamsi. Good Morning! can you provide a python code snippet to find the sum of n natural numbers using recursion?",
    config=config
)

print ("="*50)
response_json = json.loads(response.text)
print (response_json["code"])
print ("="*50)
print(response_json["is_coding_question"])