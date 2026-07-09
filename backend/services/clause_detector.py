IMPORTANT_CLAUSES = {

    "termination_clause": "Termination",

    "confidentiality_clause": "Confidentiality",

    "liability_clause": "Liability"

}


class ClauseDetector:

    @staticmethod
    def detect(data):

        missing = []

        for key, name in IMPORTANT_CLAUSES.items():

            value = data.get(key, "")

            if not value.strip():

                missing.append(name)

        return missing