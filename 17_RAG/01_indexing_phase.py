from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

resume_path = Path(__file__).parent / "VAMSI_SDET_022025.pdf"

#loading

loader = PyPDFLoader(file_path=resume_path)
docs = loader.load()

#chunking

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 400
)

chunks = splitter.split_documents(
    documents= docs
)

#vector embeddings
embedding_model = OpenAIEmbeddings(
    model= "text-embedding-3-large"
)


#vector db storage

vector_store = QdrantVectorStore.from_documents(
    documents= chunks,
    embedding= embedding_model,
    url = "http://localhost:6333",
    collection_name = "LearningRag"
)
