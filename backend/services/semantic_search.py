import re


class SemanticSearch:

    def __init__(self):
        pass

    @staticmethod
    def split_into_chunks(text, chunk_size=800):

        text = re.sub(r"\s+", " ", text)

        words = text.split()

        chunks = []

        current = []

        length = 0

        for word in words:

            current.append(word)

            length += len(word) + 1

            if length >= chunk_size:

                chunks.append(" ".join(current))

                current = []

                length = 0

        if current:

            chunks.append(" ".join(current))

        return chunks

    @staticmethod
    def search(contract_text, query, top_k=3):

        query = query.lower()

        chunks = SemanticSearch.split_into_chunks(contract_text)

        scored = []

        query_words = set(query.split())

        for chunk in chunks:

            chunk_lower = chunk.lower()

            score = 0

            for word in query_words:

                if word in chunk_lower:

                    score += chunk_lower.count(word)

            if score > 0:

                scored.append((score, chunk))

        scored.sort(key=lambda x: x[0], reverse=True)

        results = []

        for score, chunk in scored[:top_k]:

            results.append({

                "score": score,

                "text": chunk

            })

        return results

    @staticmethod
    def clause_exists(contract_text, clause_name):

        contract = contract_text.lower()

        clause = clause_name.lower()

        return clause in contract

    @staticmethod
    def keyword_frequency(contract_text):

        keywords = [

            "termination",

            "confidentiality",

            "liability",

            "payment",

            "arbitration",

            "governing law",

            "force majeure",

            "indemnity",

            "intellectual property",

            "warranty"

        ]

        contract = contract_text.lower()

        result = {}

        for keyword in keywords:

            result[keyword] = contract.count(keyword)

        return result