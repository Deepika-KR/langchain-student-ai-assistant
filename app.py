import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

from src.pdf_loader import load_and_split_pdf
from src.vector_store import create_vector_store
from src.rag_chain import ask_question


# ---------------------------------
# Load environment variables
# ---------------------------------

load_dotenv()


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Student AI Assistant",
    page_icon="🎓",
    layout="wide"
)


# ---------------------------------
# Custom CSS
# ---------------------------------

st.markdown(
    """
    <style>

    /* Main title */
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #666666;
        margin-bottom: 30px;
    }

    /* AI Answer Header */
    .ai-header {
        font-size: 22px;
        font-weight: 700;
        margin-top: 25px;
        margin-bottom: 12px;
    }

    /* Answer Card */
    .answer-card {
        background-color: #f8f9ff;
        border: 1px solid #e1e5f2;
        border-radius: 16px;
        padding: 22px;
        margin-top: 10px;
        margin-bottom: 20px;
        box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.06);
    }

    /* Upload information box */
    .info-card {
        background-color: #f7f7f7;
        border-radius: 12px;
        padding: 15px;
        margin-top: 10px;
    }

    /* Question label */
    .question-title {
        font-size: 20px;
        font-weight: 600;
        margin-bottom: 10px;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #888888;
        font-size: 13px;
        margin-top: 40px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------
# Header
# ---------------------------------

st.markdown(
    '<div class="main-title">🎓 Student AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        Upload your study material and ask questions using AI-powered RAG
    </div>
    """,
    unsafe_allow_html=True
)


# ---------------------------------
# Session State
# ---------------------------------

if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False

if "documents" not in st.session_state:
    st.session_state.documents = None


# ---------------------------------
# Sidebar
# ---------------------------------

st.sidebar.header("📚 Study Material")

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    st.sidebar.success(
        f"📄 {uploaded_file.name}"
    )

    if st.sidebar.button(
        "🚀 Process PDF",
        use_container_width=True
    ):

        with st.spinner(
            "Processing your study material..."
        ):

            try:

                # Create temporary PDF
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(
                        uploaded_file.getvalue()
                    )

                    temp_file_path = temp_file.name


                # Load and split PDF
                documents = load_and_split_pdf(
                    temp_file_path
                )


                # Store documents in session
                st.session_state.documents = documents


                # Create vector store
                create_vector_store(
                    documents
                )


                # Mark PDF as processed
                st.session_state.pdf_processed = True


                st.sidebar.success(
                    "✅ PDF processed successfully!"
                )

                st.success(
                    "🎉 Your study material is ready!"
                )


            except Exception as e:

                st.error(
                    f"❌ Error processing PDF: {str(e)}"
                )


# ---------------------------------
# PDF Status
# ---------------------------------

if st.session_state.pdf_processed:

    st.markdown(
        """
        <div class="info-card">
            ✅ <b>Document Ready</b><br>
            Your PDF has been processed successfully.
            You can now ask questions below.
        </div>
        """,
        unsafe_allow_html=True
    )

else:

    st.info(
        "👈 Upload a PDF from the sidebar and click "
        "'Process PDF' to start."
    )


# ---------------------------------
# Question Section
# ---------------------------------

st.markdown(
    '<div class="question-title">💬 Ask Your Question</div>',
    unsafe_allow_html=True
)


question = st.text_input(
    "Enter your question:",
    placeholder="Example: What is machine learning?",
    label_visibility="collapsed"
)


# ---------------------------------
# Ask AI
# ---------------------------------

if st.button(
    "🤖 Ask AI",
    use_container_width=True
):

    if not question:

        st.warning(
            "⚠️ Please enter a question."
        )


    elif not st.session_state.pdf_processed:

        st.warning(
            "⚠️ Please upload and process a PDF first."
        )


    else:

        # Display user's question
        st.markdown(
            "### 👤 Your Question"
        )

        st.info(
            question
        )


        # Generate answer
        with st.spinner(
            "🤖 AI is thinking..."
        ):

            try:

                answer = ask_question(
                    question
                )


                # AI Answer Header
                st.markdown(
                    '<div class="ai-header">🤖 AI Answer</div>',
                    unsafe_allow_html=True
                )


                # AI Answer Card
                st.markdown(
                    '<div class="answer-card">',
                    unsafe_allow_html=True
                )

                # Render Markdown answer
                st.markdown(
                    answer
                )

                st.markdown(
                    '</div>',
                    unsafe_allow_html=True
                )


            except Exception as e:

                st.error(
                    f"❌ Error generating answer: {str(e)}"
                )


# ---------------------------------
# Footer
# ---------------------------------

st.markdown(
    """
    <div class="footer">
        🎓 Student AI Assistant &nbsp; | &nbsp;
        Powered by RAG + Gemini + Pinecone
    </div>
    """,
    unsafe_allow_html=True
)