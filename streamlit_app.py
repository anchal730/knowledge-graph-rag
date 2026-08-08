import os
import uuid
import hashlib

import streamlit as st

from app.pipeline.knowledge_graph_rag import KnowledgeGraphRAG


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Knowledge Graph RAG",
    page_icon="🧠",
    layout="centered"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #777;
        margin-bottom: 30px;
    }

    .success-box {
        padding: 12px;
        border-radius: 8px;
        background-color: #e8f5e9;
        border: 1px solid #81c784;
        margin-bottom: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# TITLE
# =========================================================

st.markdown(
    '<div class="main-title">🧠 Knowledge Graph RAG</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask questions about your uploaded documents'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


if "uploaded_files" not in st.session_state:

    st.session_state.uploaded_files = set()


if "rag" not in st.session_state:

    st.session_state.rag = None


# =========================================================
# LOAD RAG SYSTEM
# =========================================================

@st.cache_resource
def load_rag():

    return KnowledgeGraphRAG()


try:

    if st.session_state.rag is None:

        with st.spinner(
            "Initializing Knowledge Graph RAG..."
        ):

            st.session_state.rag = load_rag()

except Exception as e:

    st.error(
        f"Failed to initialize RAG system: {e}"
    )

    st.stop()


# =========================================================
# SIDEBAR - UPLOAD
# =========================================================

with st.sidebar:

    st.header("📎 Upload Document")

    uploaded_file = st.file_uploader(
        "Upload a PDF",
        type=["pdf"]
    )

    st.divider()

    st.caption(
        "Uploaded documents are added to the "
        "existing knowledge base."
    )


# =========================================================
# PDF INGESTION
# =========================================================

if uploaded_file is not None:

    # Read file bytes
    file_bytes = uploaded_file.getvalue()

    # Create hash to identify same file
    file_hash = hashlib.md5(
        file_bytes
    ).hexdigest()

    # Prevent same upload repeatedly
    if file_hash not in st.session_state.uploaded_files:

        os.makedirs(
            "data/uploads",
            exist_ok=True
        )

        # Generate unique document ID
        document_id = (
            "doc_" + uuid.uuid4().hex[:12]
        )

        file_path = os.path.join(
            "data",
            "uploads",
            f"{document_id}_{uploaded_file.name}"
        )

        # Save uploaded PDF
        with open(
            file_path,
            "wb"
        ) as f:

            f.write(file_bytes)

        # =================================================
        # INGEST DOCUMENT
        # =================================================

        st.info(
            f"Processing **{uploaded_file.name}**..."
        )

        progress = st.empty()

        try:

            with st.spinner(
                "Loading, chunking, embedding and "
                "building knowledge graph..."
            ):

                stats = (
                    st.session_state.rag.ingest_pdf(

                        pdf_path=file_path,

                        document_id=document_id,

                        document_name=uploaded_file.name

                    )
                )

            # Mark as processed
            st.session_state.uploaded_files.add(
                file_hash
            )

            progress.empty()

            # =================================================
            # INGESTION RESULT
            # =================================================

            st.success(
                f"✅ {uploaded_file.name} "
                f"added to the knowledge base!"
            )

            st.write(
                f"**Pages:** {stats['pages']}"
            )

            st.write(
                f"**Chunks:** {stats['chunks']}"
            )

            st.write(
                f"**Nodes created:** {stats['nodes']}"
            )

            st.write(
                f"**Relationships created:** "
                f"{stats['relationships']}"
            )

        except Exception as e:

            st.error(
                f"❌ Document processing failed:\n\n{e}"
            )


# =========================================================
# DISPLAY CHAT HISTORY
# =========================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# =========================================================
# CHAT INPUT
# =========================================================

question = st.chat_input(
    "Ask anything about your documents..."
)


# =========================================================
# ASK QUESTION
# =========================================================

if question:

    # Display user message
    with st.chat_message("user"):

        st.markdown(
            question
        )

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # =====================================================
    # GENERATE ANSWER
    # =====================================================

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching documents and knowledge graph..."
        ):

            try:

                answer = (
                    st.session_state.rag.ask(
                        question
                    )
                )

                st.markdown(
                    answer
                )

            except Exception as e:

                answer = (
                    "Sorry, I encountered an error "
                    "while processing your question."
                )

                st.error(
                    f"{e}"
                )

                st.markdown(
                    answer
                )

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )