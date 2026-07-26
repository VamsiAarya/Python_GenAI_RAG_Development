from google import genai

client = genai.Client(api_key="<>")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents= "Hi, My name is Vamsi. Good Morning!"
)

print(response.text)