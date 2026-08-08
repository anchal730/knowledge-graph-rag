from langchain_community.document_loaders import PyPDFLoader


class DocumentLoader:
    """
    Responsible for loading PDF documents.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self):
        loader = PyPDFLoader(self.file_path)
        documents = loader.load()

        print(f"Loaded {len(documents)} pages.")

        return documents