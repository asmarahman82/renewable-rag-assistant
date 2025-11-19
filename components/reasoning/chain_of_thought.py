class Reasoner:
    """
    Optional reasoning helper.
    Does not overwrite or interfere with the current LLM logic.
    """

    def decompose(self, query: str):
        """
        Breaks complex questions into sub-questions.
        """
        return [
            f"What is the core question in: {query}?",
            f"What data from documents may answer: {query}?",
            f"How can the answer be explained simply?"
        ]

    def synthesize(self, chunks, llm_output):
        """
        Merges retrieved chunks + model answer into a structured explanation.
        """
        return {
            "supporting_chunks": chunks,
            "final_answer": llm_output
        }
