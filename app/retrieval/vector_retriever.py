class VectorRetriever:

    """
    Retrieves relevant chunks from the vector database.
    """

    def __init__(self, vector_store):

        self.vector_store = vector_store

    def retrieve(
        self,
        query,
        k=3
    ):

        print("\nSearching Vector Database...")

        return self.vector_store.search(
            query=query,
            k=k
        )