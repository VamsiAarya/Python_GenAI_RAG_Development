from ollama import Client

def get_client(host : str):

    client = Client(
        host= host
    )

    return client