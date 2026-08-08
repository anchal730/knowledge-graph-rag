from app.llm.llm import LLMService
from app.graph.entity_extractor import EntityExtractor
from app.graph.graph_builder import GraphBuilder
from app.graph.neo4j_client import Neo4jClient


def main():

    # Step 1 : LLM
    llm = LLMService().get_llm()

    # Step 2 : Entity Extractor
    extractor = EntityExtractor(llm)

    text = """
    Google acquired YouTube in 2006.

    Larry Page founded Google.

    Sundar Pichai is CEO of Google.
    """

    graph_json = extractor.extract(text)

    print("\n========== JSON ==========\n")
    print(graph_json)

    # Step 3 : Neo4j

    neo4j = Neo4jClient(
        uri="bolt://localhost:7687",
        username="neo4j",
        password="An@mik@123A"
    )

    # Step 4 : Graph Builder

    builder = GraphBuilder(neo4j)

    builder.build(graph_json)

    neo4j.close()


if __name__ == "__main__":
    main()