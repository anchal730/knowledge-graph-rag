import os
import uuid

from dotenv import load_dotenv

load_dotenv()


from app.ingestion.loader import DocumentLoader
from app.ingestion.chunker import DocumentChunker

from app.vector.embedder import EmbeddingModel
from app.vector.vectordb import VectorStore

from app.llm.llm import LLMService

from app.graph.neo4j_client import Neo4jClient

from app.pipeline.graph_ingestion import GraphIngestionPipeline

from app.retrieval.hybrid_retriever import HybridRetriever

from app.generation.answer_generator import AnswerGenerator


class KnowledgeGraphRAG:

    def __init__(self):

        print(
            "\nInitializing Knowledge Graph RAG...\n"
        )

        # -------------------------
        # LLM
        # -------------------------

        self.llm = LLMService().get_llm()

        # -------------------------
        # Embeddings
        # -------------------------

        embedding_model = (
            EmbeddingModel()
            .get_embeddings()
        )

        # -------------------------
        # Vector Store
        # -------------------------

        self.vector_store = VectorStore(
            embedding_model
        )

        # Try loading existing FAISS
        self.vector_store.load()

        # -------------------------
        # Neo4j
        # -------------------------

        self.neo4j = Neo4jClient(

            uri=os.getenv(
                "NEO4J_URI"
            ),

            username=os.getenv(
                "NEO4J_USERNAME"
            ),

            password=os.getenv(
                "NEO4J_PASSWORD"
            )

        )

        # -------------------------
        # Retriever
        # -------------------------

        self.retriever = HybridRetriever(

            self.llm,

            self.vector_store,

            self.neo4j

        )

        # -------------------------
        # Generator
        # -------------------------

        self.generator = AnswerGenerator(
            self.llm
        )

    # ==================================================
    # INGEST PDF
    # ==================================================

    def ingest_pdf(
        self,
        pdf_path,
        document_id,
        document_name
    ):

        print(
            "\n========== DOCUMENT INGESTION ==========\n"
        )

        print(
            f"Document: {document_name}"
        )

        print(
            f"Document ID: {document_id}"
        )

        # -------------------------
        # Load PDF
        # -------------------------

        loader = DocumentLoader(
            pdf_path
        )

        documents = loader.load()

        pages = len(documents)

        print(
            f"Loaded {pages} pages."
        )

        # -------------------------
        # Chunk
        # -------------------------

        chunker = DocumentChunker(

            chunk_size=1000,

            chunk_overlap=200

        )

        chunks = chunker.split(
            documents
        )

        # Add document metadata
        for chunk in chunks:

            chunk.metadata[
                "document_id"
            ] = document_id

            chunk.metadata[
                "document_name"
            ] = document_name

        chunk_count = len(chunks)

        print(
            f"Created {chunk_count} chunks."
        )

        # -------------------------
        # Add to FAISS
        # -------------------------

        self.vector_store.create(
            chunks
        )

        self.vector_store.save()

        print(
            "Document added to FAISS."
        )

        # -------------------------
        # Knowledge Graph
        # -------------------------

        graph_pipeline = (
            GraphIngestionPipeline(

                self.llm,

                self.neo4j

            )
        )

        graph_stats = graph_pipeline.ingest(
            
            chunks,
            document_id,
            document_name
        )

        print(
            "\nKnowledge Graph updated!"
        )

        # -------------------------
        # Return statistics
        # -------------------------

        return {

            "document_id":
                document_id,

            "document_name":
                document_name,

            "pages":
                pages,

            "chunks":
                chunk_count,

            "nodes":
                graph_stats[
                    "nodes_created"
                ],

            "relationships":
                graph_stats[
                    "relationships_created"
                ]

        }

    # ==================================================
    # ASK
    # ==================================================

    def ask(self, question):

        retrieval = (
            self.retriever.retrieve(
                question
            )
        )

        answer = (
            self.generator.generate(

                question,

                retrieval["vector"],

                retrieval["graph"]

            )
        )

        return answer

    # ==================================================
    # CLOSE
    # ==================================================

    def close(self):

        self.neo4j.close()