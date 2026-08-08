from app.query.query_entity_extractor import QueryEntityExtractor
from app.retrieval.vector_retriever import VectorRetriever
from app.retrieval.graph_retriever import GraphRetriever


class HybridRetriever:

    """
    Combines Vector Search and Graph Search.
    """

    def __init__(self, llm, vector_store, neo4j):

        self.query_extractor = QueryEntityExtractor(llm)

        self.vector_retriever = VectorRetriever(vector_store)

        self.graph_retriever = GraphRetriever(neo4j)

    def retrieve(self, question):

        print("\n========== HYBRID RETRIEVAL ==========")

        # -------- VECTOR SEARCH --------

        vector_docs = self.vector_retriever.retrieve(
            question,
            k=3
        )

        # -------- ENTITY EXTRACTION --------

        entity_json = self.query_extractor.extract(
            question
        )

        entities = entity_json.get("entities", [])

        print("\nEntities Found : ", entities)

        # -------- GRAPH SEARCH --------

        graph_docs = self.graph_retriever.retrieve(
            entities
        )

        return {
            "vector": vector_docs,
            "graph": graph_docs
        }