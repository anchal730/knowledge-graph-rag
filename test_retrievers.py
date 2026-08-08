from app.vector.embedder import EmbeddingModel
from app.vector.vectordb import VectorStore

from app.ingestion.loader import DocumentLoader
from app.ingestion.chunker import DocumentChunker

from app.graph.neo4j_client import Neo4jClient

from app.retrieval.vector_retriever import VectorRetriever
from app.retrieval.graph_retriever import GraphRetriever


loader = DocumentLoader("data/raw/report.pdf")

docs = loader.load()

chunks = DocumentChunker(
    1000,
    200
).split(docs)

embedding = EmbeddingModel().get_embeddings()

vector = VectorStore(embedding)

vector.create(chunks)

vector_retriever = VectorRetriever(vector)

results = vector_retriever.retrieve(
    "BMI"
)

print(results[0].page_content[:200])

graph = Neo4jClient(
    "neo4j://127.0.0.1:7687",
    "neo4j",
    "An@mik@123A"
)

graph_retriever = GraphRetriever(graph)

print(

    graph_retriever.retrieve(

        ["Google"]

    )

)

graph.close()