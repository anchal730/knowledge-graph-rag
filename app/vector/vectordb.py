import os

from langchain_community.vectorstores import FAISS


class VectorStore:

    def __init__(self, embedding_model):

        self.embedding_model = embedding_model

        # -------------------------------------------------
        # Project root
        # -------------------------------------------------

        self.project_root = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                "..",
                ".."
            )
        )

        # -------------------------------------------------
        # FAISS folder
        #
        # data/
        #   vectorstore/
        #       faiss_index/
        #           index.faiss
        #           index.pkl
        # -------------------------------------------------

        self.index_path = os.path.join(
            self.project_root,
            "data",
            "vectorstore",
            "faiss_index"
        )

        self.db = None

        print(
            "\nFAISS index directory:"
        )

        print(
            self.index_path
        )

    # ==================================================
    # CREATE / ADD DOCUMENTS
    # ==================================================

    def create(self, chunks):

        new_db = FAISS.from_documents(
            chunks,
            self.embedding_model
        )

        # -------------------------------------------------
        # First document
        # -------------------------------------------------

        if self.db is None:

            self.db = new_db

        # -------------------------------------------------
        # Additional documents
        # -------------------------------------------------

        else:

            self.db.merge_from(
                new_db
            )

        print(
            "Vector database updated successfully!"
        )

    # ==================================================
    # SEARCH
    # ==================================================

    def search(
        self,
        query,
        k=5
    ):

        if self.db is None:

            raise Exception(
                "Vector DB not initialized."
            )

        return self.db.similarity_search(
            query,
            k=k
        )

    # ==================================================
    # SAVE
    # ==================================================

    def save(self):

        if self.db is None:

            raise Exception(
                "Cannot save empty Vector DB."
            )

        # Make sure directory exists
        os.makedirs(
            self.index_path,
            exist_ok=True
        )

        # Save as:
        #
        # index.faiss
        # index.pkl

        self.db.save_local(
            folder_path=self.index_path,
            index_name="index"
        )

        print(
            "\nFAISS index saved successfully!"
        )

        print(
            f"Location: {self.index_path}"
        )

    # ==================================================
    # LOAD
    # ==================================================

    def load(self):

        # -------------------------------------------------
        # Actual file locations
        # -------------------------------------------------

        faiss_file = os.path.join(
            self.index_path,
            "index.faiss"
        )

        pickle_file = os.path.join(
            self.index_path,
            "index.pkl"
        )

        print(
            "\nChecking existing FAISS index..."
        )

        print(
            f"FAISS file: {faiss_file}"
        )

        print(
            f"Pickle file: {pickle_file}"
        )

        # -------------------------------------------------
        # Check FAISS file
        # -------------------------------------------------

        if not os.path.exists(
            faiss_file
        ):

            print(
                "No FAISS index found."
            )

            return False

        # -------------------------------------------------
        # Check pickle file
        # -------------------------------------------------

        if not os.path.exists(
            pickle_file
        ):

            print(
                "FAISS metadata file missing."
            )

            return False

        # -------------------------------------------------
        # Load existing FAISS
        # -------------------------------------------------

        try:

            self.db = FAISS.load_local(

                folder_path=self.index_path,

                embeddings=self.embedding_model,

                index_name="index",

                allow_dangerous_deserialization=True

            )

            print(
                "\nExisting FAISS index "
                "loaded successfully!"
            )

            return True

        except Exception as e:

            print(
                "\nFailed to load FAISS index."
            )

            print(
                f"Error: {e}"
            )

            self.db = None

            return False

    # ==================================================
    # GET DATABASE
    # ==================================================

    def get_db(self):

        return self.db