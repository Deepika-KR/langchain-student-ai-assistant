import os

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)

from langchain_pinecone import PineconeVectorStore


# -----------------------------------------
# Create Pinecone Vector Store
# -----------------------------------------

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


# -----------------------------------------
# Ask Question
# -----------------------------------------

def ask_question(question):

    # Get vector store
    vector_store = get_vector_store()


    # Create retriever
    retriever = vector_store.as_retriever(
        search_kwargs={
            "k": 4
        }
    )


    # Retrieve relevant documents
    documents = retriever.invoke(
        question
    )


    # Create context
    context = "\n\n".join(
        document.page_content
        for document in documents
    )


    # Create Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.8-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.2
    )


    # RAG Prompt
    prompt = f"""
You are a helpful Student AI Assistant.

Answer the student's question using ONLY the
information provided in the context.

If the answer is not available in the context,
say exactly:

"I couldn't find the answer in the uploaded study material."

Explain the answer in a simple and student-friendly way.

Use Markdown formatting when useful.

Context:
{context}

Student Question:
{question}

Answer:
"""


    # Get Gemini response
    response = llm.invoke(
        prompt
    )


    # -----------------------------------------
    # Convert Gemini response into plain text
    # -----------------------------------------

    response = llm.invoke(prompt)

    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, dict):

                if item.get("type") == "text":
                    text = item.get("text")

                    if text:
                        text_parts.append(text)

            elif isinstance(item, str):

                text_parts.append(item)

        return "\n\n".join(text_parts).strip()

    return str(content)