class HealthScore:

    @staticmethod
    def calculate(data):

        score = 100

        score -= int(data.get("risk_score", 5)) * 8

        if not data.get("termination_clause", "").strip():
            score -= 10

        if not data.get("confidentiality_clause", "").strip():
            score -= 10

        if not data.get("liability_clause", "").strip():
            score -= 10

        return max(score, 0)