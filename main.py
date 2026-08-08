from app.pipeline.knowledge_graph_rag import KnowledgeGraphRAG


def main():

    print("\n========== STARTING RAG ==========\n")

    rag = KnowledgeGraphRAG()

    try:

        stats = rag.ingest_pdf(
            pdf_path="data/raw/report.pdf",
            document_id="doc_001",
            document_name="report.pdf"
        )

        print("\n========== INGESTION COMPLETE ==========\n")

        print(
            f"Document      : {stats['document_name']}"
        )

        print(
            f"Pages         : {stats['pages']}"
        )

        print(
            f"Chunks        : {stats['chunks']}"
        )

        print(
            f"Nodes Created : {stats['nodes']}"
        )

        print(
            f"Relationships : {stats['relationships']}"
        )

    finally:

        rag.close()


if __name__ == "__main__":

    main()