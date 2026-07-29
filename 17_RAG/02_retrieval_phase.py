from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()
openai_client = OpenAI()

#vector embeddings
embedding_model = OpenAIEmbeddings(
    model= "text-embedding-3-large"
)

#retrieve the collection from vectordb

vector_db = QdrantVectorStore.from_existing_collection(
    collection_name="LearningRag",
    url= "http://localhost:6333",
    embedding= embedding_model
)


user_query = input("ASk your query: ")

search_results  = vector_db.similarity_search(query= user_query)


context  = ""
for result in search_results:
    # print("---------"*10)
    # print(f"Search Result: {search_results}")
    
    page_label = result.metadata["page_label"]
    source = result.metadata["source"]
    content = result.page_content

    current_context = f"Page Content: {content}, \n File Location: {source}, \n Page Number: {page_label} \n\n"
    # print(f"Current : {current_context}")
    # print("---------"*10)
    context = context+current_context


SYSTEM_PROMPT = f"""
You are a helpful assistant who answers user's questions based on the available context retrieved from the PDF document, along with 
Page content, Page number & Source of the page.

You will answer the queries only based on the context that has been provided & also guide user to navigate to the
right page number to get more insights.

Context : {context}

"""

# print(SYSTEM_PROMPT)

response = openai_client.chat.completions.create(
    model= "gpt-4o-mini",
    messages = [
        {
            "role":"system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_query
        }
    ]
)

print("==="*50)
print(response.choices[0].message.content)
print("==="*50)
