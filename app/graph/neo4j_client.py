from neo4j import GraphDatabase


class Neo4jClient:

    def __init__(self, uri, username, password):

        self.driver = GraphDatabase.driver(
            uri,
            auth=(username, password)
        )

    # -----------------------------
    # Close connection
    # -----------------------------
    def close(self):

        self.driver.close()

    # -----------------------------
    # Test connection
    # -----------------------------
    def test_connection(self):

        with self.driver.session() as session:

            result = session.run(
                "RETURN 'Connected Successfully!' AS message"
            )

            print(
                result.single()["message"]
            )

    # -----------------------------
    # Create Entity (Node)
    # -----------------------------
    def create_entity(
        self,
        name,
        entity_type
    ):

        # Convert label to Neo4j-safe format
        entity_type = (
            entity_type
            .replace(" ", "_")
            .replace("-", "_")
            .replace("/", "_")
            .upper()
        )

        query = f"""
        MERGE (n:{entity_type} {{name:$name}})
        """

        with self.driver.session() as session:

            result = session.run(
                query,
                name=name
            )

            summary = result.consume()

            return summary.counters.nodes_created

    # -----------------------------
    # Create Relationship
    # -----------------------------
    def create_relationship(
        self,
        source,
        target,
        relationship
    ):

        # Convert relationship type
        # to Neo4j-safe format
        relationship = (
            relationship
            .replace(" ", "_")
            .replace("-", "_")
            .replace("/", "_")
            .upper()
        )

        query = f"""
        MATCH (a {{name:$source}})
        MATCH (b {{name:$target}})

        MERGE (a)-[:{relationship}]->(b)
        """

        with self.driver.session() as session:

            result = session.run(
                query,
                source=source,
                target=target
            )

            summary = result.consume()

            return summary.counters.relationships_created

    # -----------------------------
    # Get all neighbours of entity
    # -----------------------------
    def get_related_nodes(
        self,
        entity
    ):

        query = """
        MATCH (a {name:$entity})-[r]-(b)

        RETURN
            a.name AS source,
            type(r) AS relation,
            b.name AS target
        """

        with self.driver.session() as session:

            result = session.run(
                query,
                entity=entity
            )

            return [
                record.data()
                for record in result
            ]

    # -----------------------------
    # Get all nodes
    # -----------------------------
    def get_all_nodes(self):

        query = """
        MATCH (n)

        RETURN n
        """

        with self.driver.session() as session:

            result = session.run(query)

            return [
                record.data()
                for record in result
            ]

    # -----------------------------
    # Get all relationships
    # -----------------------------
    def get_all_relationships(self):

        query = """
        MATCH (a)-[r]->(b)

        RETURN
            a.name AS source,
            type(r) AS relation,
            b.name AS target
        """

        with self.driver.session() as session:

            result = session.run(query)

            return [
                record.data()
                for record in result
            ]

    # -----------------------------
    # Create Document
    # -----------------------------
    def create_document(
        self,
        document_id,
        document_name
    ):

        query = """
        MERGE (d:Document {
            id: $document_id
        })

        SET d.name = $document_name

        RETURN d
        """

        with self.driver.session() as session:

            session.run(
                query,
                document_id=document_id,
                document_name=document_name
            )

    # -----------------------------
    # Link Document -> Entity
    # -----------------------------
    def link_document_entity(
        self,
        document_id,
        entity_name
    ):

        query = """
        MATCH (d:Document {
            id: $document_id
        })

        MATCH (e {
            name: $entity_name
        })

        MERGE (d)-[:CONTAINS]->(e)
        """

        with self.driver.session() as session:

            session.run(
                query,
                document_id=document_id,
                entity_name=entity_name
            )

    # -----------------------------
    # Delete Entire Graph
    # -----------------------------
    def clear_graph(self):

        query = """
        MATCH (n)

        DETACH DELETE n
        """

        with self.driver.session() as session:

            session.run(query)