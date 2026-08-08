class GraphBuilder:

    def __init__(self, neo4j_client):

        self.neo4j = neo4j_client

    # ==================================================
    # BUILD KNOWLEDGE GRAPH
    # ==================================================

    def build(
        self,
        graph_json,
        document_id,
        document_name
    ):

        entities = graph_json.get(
            "entities",
            []
        )

        relationships = graph_json.get(
            "relationships",
            []
        )

        nodes_created = 0
        relationships_created = 0

        # ----------------------------------------------
        # Create Document Node
        # ----------------------------------------------

        self.neo4j.create_document(
            document_id,
            document_name
        )

        # ----------------------------------------------
        # Create Entity Nodes
        # ----------------------------------------------

        print("\nCreating Nodes...")

        for entity in entities:

            created = self.neo4j.create_entity(
                entity["name"],
                entity["type"]
            )

            nodes_created += created

            # Link entity to document
            self.neo4j.link_document_entity(
                document_id,
                entity["name"]
            )

            print(entity)

        # ----------------------------------------------
        # Create Relationships
        # ----------------------------------------------

        print("\nCreating Relationships...")

        for relation in relationships:

            created = self.neo4j.create_relationship(
                relation["source"],
                relation["target"],
                relation["type"]
            )

            relationships_created += created

            print(relation)

        # ----------------------------------------------
        # Return Statistics
        # ----------------------------------------------

        return {
            "nodes_created": nodes_created,
            "relationships_created": relationships_created
        }