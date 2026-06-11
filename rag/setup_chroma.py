from pathlib import Path
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

docs = []

for file in Path("rag/policies").glob("*.txt"):

    text = file.read_text()

    docs.append(
        Document(
            page_content=text,
            metadata={"source": file.name}
        )
    )

embeddings = OpenAIEmbeddings()

db = Chroma.from_documents(
    docs,
    embeddings,
    persist_directory="rag/chroma_db"
)

print("Loaded policies.")
