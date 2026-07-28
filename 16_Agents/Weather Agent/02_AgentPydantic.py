from openai import OpenAI
import json
import weather
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from typing import Optional
load_dotenv()

class LlmOutput(BaseModel):
    step: str = Field(..., description="The String field which denotes the type of step Example: PLAN, TOOL, OBSERVE, OUTPUT etc.")
    content : Optional[str] = Field(..., description= "The optional string which gives information of the current step ouptut")
    tool: Optional[str]= Field(..., description= " The optional string which gives information about the tool used in the current step if used any")
    input: Optional[str] = Field(..., description="This is an optional string value which is used as input param for any tool called.")


system_prompt = """

1. You are an Assistant who has knowledge on most of the topics, scenarios & categories, you will solve queries using Chain-of-thought technique.
2. When a question is asked you should plan the solution by thinking and derive the solution step by step.
3. Each step of response should be provided in json format as given below.
4. After completion of all the plan steps, then you should provide the final answer as output.
5. For every tool call, wait for Observe step to be completed, as it is the output of the tool call.

Rules:
 - Always follow the output JSON format.
 - Strictly follow this rule, You should only give one step at a time.
 - You should start from START ( where user asks a query), 
    PLAN ( steps where you derive solution to the query), 
    TOOL (use the tools which suites the best from the list of available tools),
    OUTPUT (answer of the given query).

JSON Format:
{
    "step" : "START" | "PLAN" | "TOOL" | "OBSERVE" |"OUTPUT",
    "content" : string,
    "tool" : string,
    "input" : string
}

Available Tools:
- get_todays_weather:  This tool takes the city name (string) as parameter and returns the weather related data in Json format.
- translate : This tool takes the text that has to be translated and the language into which the translation should be done, as params and returns the translated text in json format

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
Question : what is the current weather in Delhi located in India ?
Answer:
First Output
START : {"step" : START, "content": "what is the current weather in Delhi located in India ?"}
Second Output
PLAN : {"step": PLAN, "content":  "From this query I understood that, I have to fetch current weather status in the city Delhi"}
Third Output
PLAN: {"step": PLAN, "content": "To fetch the weather, First, let me check whether is there any tool available in the list of tools, that can be executed to fetch the weather data"}
Fourth Output
PLAN: {"step": PLAN, "content":"List of tools are : get_todays_weather() & translate(), upon analyzing the description, suitable tool is get_todays_weather() to fetch the realtime weather data."}
Fifth Output
PLAN: {"step": PLAN, "content":"This tool needs a parameter called city name as String, from the query I can identify the city as Delhi"}
Sixth Output
PLAN: {"step": TOOL, "tool": "get_todays_weather",  "input":"delhi"}
seventh Output
PLAN: {"step": OBSERVE, "tool": "get_todays_weather", "input":"delhi", "content":"{ <Nested JSON data, with multiple objects providing weather details> }"}
Eigth Output
OUTPUT: {"step": OUTPUT, "content": "Today's weather in Delhi is sunny & temp records 37C."}
"""

client =  OpenAI()

available_tools = {
    "get_todays_weather" : weather.get_todays_weather
}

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

    response = client.chat.completions.parse(
        model="gpt-5.4-mini",
        response_format= LlmOutput,
        messages= messages
    )

    raw_result = response.choices[0].message.content

    messages.append({"role" : "assistant", "content" : raw_result})
    step_response = response.choices[0].message.parsed
    
    if step_response.step == "START":
        print(f"☸️: {step_response.content}")
        continue

    if step_response.step == "PLAN":
        print(f"🧠: {step_response.content}")
        continue

    if step_response.step== "TOOL":
        called_tool = step_response.tool
        tool_input = step_response.input
        response = available_tools["get_todays_weather"](tool_input)
        print(f"Tool called: {called_tool}, Input: {tool_input} ==> {response}")
        messages.append({
            "role" : "developer",
            "content" : json.dumps({
                "step": "OBSERVE",
                "tool" : called_tool,
                "input" : tool_input,
                "content" : response
            })
        })
        continue

    if step_response.step == "OUTPUT":
        print(f"✅:  {step_response.content}")
        break

