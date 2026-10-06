import os

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_pinecone import PineconeVectorStore


def create_vector_store(documents):

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    vector_store = PineconeVectorStore.from_documents(
        documents,
        embedding=embeddings,
        index_name=os.getenv("PINECONE_INDEX_NAME")
    )

    return vector_store


def get_vector_store():

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    vector_store = PineconeVectorStore(
        index_name=os.getenv("PINECONE_INDEX_NAME"),
        embedding=embeddings
    )

    return vector_store


def ask_question(question):

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 4}
    )

    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    from langchain_google_genai import ChatGoogleGenerativeAI

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.8-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.2
    )

    prompt = f"""
You are a helpful Student AI Assistant.

Answer the student's question using ONLY the
information provided in the context.

If the answer is not available in the context,
say:

"I couldn't find the answer in the uploaded study material."

Explain the answer in a simple and student-friendly way.

Context:
{context}

Student Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content