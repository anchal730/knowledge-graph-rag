from app.prompts.answer_prompt import ANSWER_PROMPT


class AnswerGenerator:

    def __init__(self, llm):

        self.llm = llm

    def generate(

        self,

        question,

        vector_docs,

        graph_docs

    ):

        print("\n========== GENERATING ANSWER ==========\n")

        # -------------------------------
        # Vector Context
        # -------------------------------

        vector_context = "\n\n".join(

            [

                doc.page_content

                for doc in vector_docs

            ]

        )

        # -------------------------------
        # Graph Context
        # -------------------------------

        graph_context = "\n".join(

            [

                f"{item['source']} -[{item['relation']}]-> {item['target']}"

                for item in graph_docs

            ]

        )

        prompt = ANSWER_PROMPT.format(

            question=question,

            vector_context=vector_context,

            graph_context=graph_context

        )

        response = self.llm.invoke(prompt)

        return response.content