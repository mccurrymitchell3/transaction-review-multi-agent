from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from helper import log_node
from dotenv import load_dotenv

load_dotenv()

db = Chroma(
    persist_directory="rag/chroma_db",
    embedding_function=OpenAIEmbeddings()
)


def researcher_node(state):

    docs = db.similarity_search(
        state["query"],
        k=3
    )

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    output = {
        "retrieved_docs": context
    }

    log_node("researcher", state, output)

    return output
