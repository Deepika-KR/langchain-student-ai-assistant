# 🎓 Student AI Assistant: Chat with Your Study Material

A **RAG (Retrieval-Augmented Generation)** web app that lets students **upload any PDF** of study material and **ask questions about it**. The PDF is split into chunks, embedded with **Google Gemini**, and stored in **Pinecone**. When a student asks a question, the most relevant chunks are retrieved and **Gemini** writes a clear, student-friendly answer based only on the uploaded material.

> 📚 Upload your notes → 🚀 Process the PDF → 💬 Ask questions → 🤖 Get answers grounded in your own material

---

## ✨ Features

- 📤 **Upload any PDF** right from the sidebar
- ✂️ **Automatic chunking**: 1000-character chunks with a 200-character overlap
- 🧠 **Gemini embeddings** (`gemini-embedding-001`) stored in **Pinecone**
- 🔍 **Semantic search**: retrieves the top 4 most relevant chunks for each question
- 🛡️ **Grounded answers only**: if the answer isn't in your PDF, it says *"I couldn't find the answer in the uploaded study material."*
- 📝 **Markdown-formatted answers** that are easy to read
- 🎨 **Polished Streamlit UI** with custom styling, status cards, and answer cards

---

## 🏗️ How It Works

```
                    📤 PROCESS PDF                                  💬 ASK A QUESTION

 Upload PDF ──► PyPDFLoader ──► Text Splitter ──► Gemini        Question ──► Gemini Embedding
                                (1000 / 200)      Embeddings                       │
                                                      │                            ▼
                                                      ▼                     Pinecone search
                                               ┌─────────────┐   ◄────────  (top 4 chunks)
                                               │  Pinecone   │                     │
                                               │   Index     │                     ▼
                                               └─────────────┘           Prompt (context + question)
                                                                                   │
                                                                                   ▼
                                                                          Gemini LLM ──► Answer
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [LangChain](https://www.langchain.com/) | PDF loading, text splitting, and vector store integration |
| [Google Gemini](https://ai.google.dev/) | LLM and embeddings |
| [Pinecone](https://www.pinecone.io/) | Vector database |
| [PyPDF](https://pypi.org/project/pypdf/) | Reading PDF files |
| [Streamlit](https://streamlit.io/) | Web interface |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Loads API keys from `.env` |

---

## 📁 Project Structure

```
langchain-student-ai-assistant/
├── app.py                  # Streamlit UI: upload, process, and ask
├── src/
│   ├── pdf_loader.py       # Loads the PDF and splits it into chunks
│   ├── vector_store.py     # Creates embeddings and stores them in Pinecone
│   └── rag_chain.py        # Retrieves context and generates the answer with Gemini
├── data/                   # Sample PDFs to try the app with
│   ├── Gen AI.pdf
│   └── Python_Programming_Notes.pdf
├── requirements.txt        # Python dependencies
└── .env                    # Your API keys (create this yourself, never commit it!)
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)
- A [Pinecone account and API key](https://app.pinecone.io/) (the free tier works)

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/langchain-student-ai-assistant.git
cd langchain-student-ai-assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a Pinecone index

The app does **not** create the index for you, so create one in the [Pinecone console](https://app.pinecone.io/) first:

| Setting | Value |
|---------|-------|
| **Name** | `student-ai-assistant` (or any name: lowercase letters, numbers, and hyphens) |
| **Dimensions** | `3072` |
| **Metric** | `cosine` |
| **Type** | Serverless |

> `gemini-embedding-001` produces **3072-dimensional** vectors by default, so the index dimension must match.

### 5. Create a `.env` file

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=student-ai-assistant
```

### 6. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**.

---

## 💡 How to Use

1. In the sidebar, **upload a PDF**. You can try one of the samples in the `data/` folder.
2. Click **🚀 Process PDF** and wait for *"Your study material is ready!"*
3. Type your question, for example:
   ```
   What is machine learning?
   Explain Python lists with an example.
   What is the difference between AI and Generative AI?
   ```
4. Click **🤖 Ask AI** to get your answer.

> ⚠️ Every PDF you process is **added** to the same Pinecone index. Answers may draw on all the PDFs you've uploaded so far. To start fresh, clear the index in the Pinecone console.

---

## ⚙️ Configuration

| Setting | Location | Default |
|---------|----------|---------|
| Chunk size / overlap | `src/pdf_loader.py` | `1000` / `200` |
| Embedding model | `src/vector_store.py`, `src/rag_chain.py` | `models/gemini-embedding-001` |
| LLM model | `src/rag_chain.py` | `gemini-3.8-flash` |
| Retrieved chunks (`k`) | `src/rag_chain.py` | `4` |
| Temperature | `src/rag_chain.py` | `0.2` |

---

## 🔒 Security

Never commit your `.env` file. Add a `.gitignore`:

```gitignore
.env
venv/
__pycache__/
.idea/
```

---

## 🔮 Ideas for Improvement

- Use a separate Pinecone **namespace** for each PDF so answers come only from the current document
- Show the **source page numbers** next to each answer
- Add **chat history** for follow-up questions
- Support **multiple file uploads** and other formats (DOCX, TXT)
- **Stream** answers as they're generated

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repo and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this project helped you study smarter, give it a star!
