class GraphRetriever:

    """
    Retrieves information from Neo4j.
    """

    def __init__(self, neo4j_client):

        self.neo4j = neo4j_client

    def retrieve(
        self,
        entities
    ):

        print("\nSearching Knowledge Graph...")

        graph_context = []

        for entity in entities:

            result = self.neo4j.get_related_nodes(
                entity
            )

            graph_context.extend(result)

        return graph_context