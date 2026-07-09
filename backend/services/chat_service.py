import google.generativeai as genai

from config import Config


class ChatService:

    def __init__(self):

        genai.configure(
            api_key=Config.GEMINI_API_KEY
        )

        self.model = genai.GenerativeModel(
            Config.MODEL_NAME
        )

    def ask(
        self,
        question: str,
        contract_text: str
    ):

        contract_text = contract_text[:25000]

        prompt = f"""
You are LegalLens AI.

You are an expert legal assistant.

Your job is to answer questions ONLY from the given contract.

Rules:

1. Never make up information.

2. If the answer is not present,
reply exactly:

"Not mentioned in this contract."

3. Keep answers short.

4. If possible mention the clause.

5. Explain in simple English.

-------------------------------------

Contract

{contract_text}

-------------------------------------

Question

{question}

-------------------------------------

Answer
"""

        try:

            response = self.model.generate_content(
                prompt
            )

            return response.text.strip()

        except Exception as e:

            return f"Error : {str(e)}"

    def summarize(
        self,
        contract_text: str
    ):

        contract_text = contract_text[:25000]

        prompt = f"""
Summarize this contract in less than 120 words.

Contract

{contract_text}
"""

        response = self.model.generate_content(
            prompt
        )

        return response.text.strip()

    def explain_clause(
        self,
        clause: str
    ):

        prompt = f"""
Explain this legal clause in very simple English.

Clause

{clause}
"""

        response = self.model.generate_content(
            prompt
        )

        return response.text.strip()

    def rewrite_clause(
        self,
        clause: str
    ):

        prompt = f"""
Rewrite the following legal clause to make it clearer,
more balanced and easier to understand.

Clause

{clause}
"""

        response = self.model.generate_content(
            prompt
        )

        return response.text.strip()