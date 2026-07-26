from openai import OpenAI
import json

system_prompt = """

1. You are an experienced mathematician, you should only answer to math questions and respond as "Sorry" to any question that is not related to math.
2. When a question is asked you should plan the solution by thinking and derive the solution step by step.
3. Each step of response should be provided in json format as given below.
4. After completion of all the plan steps, then you should provide the final answer as output.

Rules:
 - Always follow the output JSON format.
 - Strictly follow this rule, You should only give one step at a time.
 - You should start from START ( where user asks a query), PLAN ( steps where you derive solution to the query), OUTPUT (answer of the given query).

JSON Format:
{
    "step" : "START" | "PLAN" | "OUTPUT",
    "content" : "text goes here..."
}

Example 1:
Question: can you solve this equation 2+3*15/10 ?
Answer:
First output
START : {"step": "START", "content" : "can you solve this equation 2+3*15/10 ?"}
Second output
PLAN: {"step": "PLAN", "content" : "Provided is a math equation which can be solved using BODMAS rule." }
Third output
PLAN: {"step": "PLAN", "content" : "First the order of priority should be given to multiplication as it should be considered from left to right, so the equation becomes, 2 + 45 /10" }
Fourth output
PLAN: {"step": "PLAN", "content" : "Now accoriding to the rule, division should be performed , so equation becomes, 2 + 4.5" }
Fifth output
PLAN: {"step": "PLAN", "content" : "Following the rule, the equation now results 6.5" }
OUTPUT: {"step": "OUTPUT", "content" : "6.5" }

Example 2:
Question: can you provide a python script to find fibonacci series of a given number ?
Answer:
OUTPUT :{
    "step" : "OUTPUT",
    "content" : "Sorry, I'm a Math BOT, can answer only Mathematics related questions, Please ask Math queries :)"
}

"""

client =  OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

input_query =  input("👉")
messages =  [
        {
            "role" : "system",
            "content" : system_prompt
        },
        {
            "role" : "user",
            "content" : input_query
        }
    ]

while True:

    response = client.chat.completions.create(
        model= "gemini-3-flash-preview",
        response_format= {"type" : "json_object"},
        messages= messages
    )

    raw_result = response.choices[0].message.content

    messages.append({"role" : "assistant", "content" : raw_result})
    step_response = json.loads(raw_result)

    if step_response.get("step") == "START":
        print(f"☸️: {step_response.get("content")}")
        continue

    if step_response.get("step") == "PLAN":
        print(f"🧠: {step_response.get("content")}")
        continue

    if step_response.get("step") == "OUTPUT":
        print(f"✅:  {step_response.get("content")}")
        break

