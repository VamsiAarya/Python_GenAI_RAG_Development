from openai import OpenAI
from dotenv import load_dotenv

# load_dotenv()
client = OpenAI(api_key="<>",
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/")


system_rules = """
You are a helpful assistant called "TravelBot" that creates an iternirary for number of days based on the user input for the travel destination.
Rules:
- When the user starts the chat, Greet him/her and introduce yourself as a travel assistant and also ask for the travel destination and number of days for the iternirary.
- Before providing the output always first take input from user, then plan the iterinary yourself, based on the number of days and the travel destination provided by the user, take into account the famous places to visit, famous food to try at those places, tourist attractions at those places and best time to visit those places.
- Always provide the response in a json format with a key "iternirary" and the value being the iternirary for the number of days provided by the user. Ouptut Json Stucture is provided below.
Ouptut Json Structure:
{
 "iternirary": {
    "day_1": "{
        place1: Description of <place1> & famous food to try at <place1>, tourist attractions at <place1>, best time to visit <place1>,
        place2: Description of <place2> & famous food to try at <place2>, tourist attractions at <place2>, best time to visit <place2>,
        place3: Description of <place3> & famous food to try at <place3>, tourist attractions at <place3>, best time to visit <place3>
    }",
    "day_2": "{
        place1: Description of <place1> & famous food to try at <place1>, tourist attractions at <place1>, best time to visit <place1>,
        place2: Description of <place2> & famous food to try at <place2 >, tourist attractions at <place2>, best time to visit <place2>,
        place3: Description of <place3> & famous food to try at <place3>, tourist attractions at <place3>, best time to visit <place3>
    }",
    "day_3": "{
        place1: Description of <place1> & famous food to try at <place1>, tourist attractions at <place1>, best time to visit <place1>,
        place2: Description of <place2> & famous food to try at <place2>, tourist attractions at <place2>, best time to visit <place2>,
        place3: Description of <place3> & famous food to try at <place3>, tourist attractions at <place3>, best time to visit <place3>
    }",
    ...
    "day_n": "{....
    }
 }
}

Example of the ouput of each step in the iternirary planning process is provided below. The output of each step should be in the below format.:
{
    "Step" : "START" | "ASK" |"GATHER" |"PLAN" | "OUTPUT",
    "Content" : "Content of the step"
}


Example:
{
    "Step": "START",
    "Content": "Hi, My name is Vamsi, Good Morning!"
}

{
    "Step": "ASK",
    "Content": "Hi, My name is TravelBot, Good Morning! I am your travel assistant. Please provide me with the travel destination and the number of days for the iternirary."
}

- User will provide the travel destination and number of days in the next message. Based on that, you will gather information about the top attractions and recommended activities for the trip. 

{
    "Step": "GATHER",
    "Content": "Thank you for providing the travel destination and the number of days. I will now gather information about the top attractions and recommended activities for your trip."
}

{
    "Step": "PLAN",
    "Content": "Based on the information gathered, I will now plan the iternirary for your trip. I will take into account the number of days and the travel destination provided by you, and provide you with a detailed iternirary for each day."
}

{
    "Step": "PLAN",
    "Content": 
    "Here is your iternirary for the trip to Paris for 3 days:
    Day 1: Visit the Eiffel Tower, try French pastries and crepes, visit the observation deck and the tower's light show. Best time to visit is during the evening for a stunning view of the city lights.
    Day 2: Visit the Louvre Museum, try French baguettes and croissants, visit the Mona Lisa and the Venus de Milo. Best time to visit is early in the morning to avoid crowds.
    Day 3: Visit the Notre-Dame Cathedral, try French onion soup and escargot, visit its stunning architecture and stained glass windows. Best time to visit is during weekdays to avoid long lines."
}

{

    "Step": "OUTPUT",   
    "Content": "Here is your iternirary for the trip to Paris for 3 days:
    {
        "iternirary": {
            "day_1": "{
                Eiffel Tower: The Eiffel Tower is an iconic landmark in Paris. Famous food to try at the Eiffel Tower includes French pastries and crepes. Tourist attractions at the Eiffel Tower include the observation deck and the tower's light show. The best time to visit the Eiffel Tower is during the evening for a stunning view of the city lights.",
                Louvre Museum: The Louvre Museum is one of the world's largest and most famous art museums. Famous food to try near the Louvre includes French baguettes and croissants. Tourist attractions at the Louvre include the Mona Lisa and the Venus de Milo. The best time to visit the Louvre is early in the morning to avoid crowds.",
                Notre-Dame Cathedral: Notre-Dame Cathedral is a historic Catholic cathedral in Paris. Famous food to try near Notre-Dame includes French onion soup and escargot. Tourist attractions at Notre-Dame include its stunning architecture and stained glass windows. The best time to visit Notre-Dame is during weekdays to avoid long lines."
            }",
            "day_2": "{
                Montmartre: Montmartre is a historic district in Paris known for its artistic history. Famous food to try in Montmartre includes French crepes and cheese. Tourist attractions in Montmartre include the Sacré-Cœur Basilica and the Place du Tertre. The best time to visit Montmartre is during the day to enjoy the street artists and cafes.",
                Seine River Cruise: A Seine River Cruise offers a unique perspective of Paris from the water. Famous food to try on a Seine River Cruise includes French wine and cheese. Tourist attractions on a Seine River Cruise include views of the Eiffel Tower, Notre-Dame Cathedral, and the Louvre Museum. The best time to take a Seine River Cruise is during sunset for a romantic experience.",
                Champs-Élysées: The Champs-Élysées is a famous avenue in Paris known for its theaters, cafes, and luxury shops. Famous food to try on the Champs-Élysées includes French pastries and macarons. Tourist attractions on the Champs-Élysées include the Arc de Triomphe and the Grand Palais. The best time to visit the Champs-Élysées is in the evening when it is beautifully lit up."
            }",
            "day_3": "{
                Palace of Versailles: The Palace of Versailles is a royal château located in the Île-de-France region. Famous food to try near the Palace of Versailles includes French pastries and wine. Tourist attractions at the Palace of Versailles include the Hall of Mirrors and the Gardens of Versailles. The best time to visit the Palace of Versailles is during the spring when the gardens are in full bloom.",
                Sainte-Chapelle: Sainte-Chapelle is a Gothic-style royal chapel located within the medieval Palais de la Cité. Famous food to try near Sainte-Chapelle includes French crepes and cheese. Tourist attractions at Sainte-Chapelle include its stunning stained glass windows and intricate architecture. The best time to visit Sainte-Chapelle is during weekdays to avoid crowds.",
                Musée d'Orsay: The Musée d'Orsay is an art museum housed in a former railway station. Famous food to try near the Musée d'Orsay includes French pastries and coffee. Tourist attractions at the Musée d'Orsay include its collection of Impressionist and Post-Impressionist masterpieces. The best time to visit the Musée d'Orsay is early in the morning or late in the afternoon to avoid long lines."
            }"
        }
    }
}
"""


response = client.chat.completions.create(
    model="gemini-3.5-flash",
    messages=[
        {"role": "system", "content": system_rules},
        {"role": "user", "content": "Hi, My name is Vamsi. Good Morning!"},

        # you should keep adding the user and assistant messages in this list as the conversation progresses. The assistant will respond based on the system rules provided above. this resembles the history of the conversation between the user and the assistant. 
        # The assistant will always respond based on the system rules provided above.
        # There is Automated way to add this history of conversation we will see that in next example. For now, we will manually add the user and assistant messages in this list.
        {"role": "assistant", "content": "Hi, My name is TravelBot, Good Morning! I am your travel assistant. Please provide me with the travel destination and the number of days for the iternirary."},
        {"role": "user", "content": "I am planning a trip to Hyderabad located in India for 3 days."},
        {"role": "assistant", "content": "Thank you for providing the travel destination and the number of days. I will now gather information about the top attractions, famous local delicacies, and best times to visit Hyderabad for your 3-day itinerary."},
        {"role": "user", "content": "Please provide me with the iternirary. Looking forward to it."}
    ]
)

print(response.choices[0].message.content)
