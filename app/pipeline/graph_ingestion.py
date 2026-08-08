from app.graph.entity_extractor import EntityExtractor
from app.graph.graph_builder import GraphBuilder


class GraphIngestionPipeline:

    def __init__(
        self,
        llm,
        neo4j_client
    ):

        self.extractor = EntityExtractor(
            llm
        )

        self.builder = GraphBuilder(
            neo4j_client
        )

    # ==================================================
    # INGEST CHUNKS
    # ==================================================

    def ingest(
        self,
        chunks,
        document_id,
        document_name
    ):

        total_nodes = 0
        total_relationships = 0

        total_chunks = len(chunks)

        print(
            "\n========== GRAPH INGESTION =========="
        )

        for index, chunk in enumerate(
            chunks,
            start=1
        ):

            print(
                f"\nProcessing Chunk "
                f"{index}/{total_chunks}"
            )

            # ------------------------------------------
            # Extract entities + relationships
            # ------------------------------------------

            graph_json = (
                self.extractor.extract(
                    chunk.page_content
                )
            )

            # ------------------------------------------
            # Build graph
            # ------------------------------------------

            result = self.builder.build(

                graph_json,

                document_id,

                document_name

            )

            total_nodes += (
                result["nodes_created"]
            )

            total_relationships += (
                result[
                    "relationships_created"
                ]
            )

        print(
            "\n========== GRAPH INGESTION COMPLETE =========="
        )

        print(
            f"Nodes Created: {total_nodes}"
        )

        print(
            f"Relationships Created: "
            f"{total_relationships}"
        )

        return {

            "nodes_created":
                total_nodes,

            "relationships_created":
                total_relationships

        }