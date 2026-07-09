from services.llm_service import LLMService
from prompts.prompts import SYSTEM_PROMPT


class ContractAnalyzer:

    def __init__(self):

        self.llm = LLMService()

    def analyze(self, contract_text: str):

        contract_text = contract_text[:25000]

        prompt = f"""
{SYSTEM_PROMPT}

Analyze the following legal contract.

Return ONLY valid JSON.

Contract:

{contract_text}
"""

        result = self.llm.extract_json(prompt)

        # ----------------------------
        # Risk Level
        # ----------------------------

        score = result["risk_score"]

        if score <= 3:
            risk_level = "Low"

        elif score <= 6:
            risk_level = "Medium"

        else:
            risk_level = "High"

        result["risk_level"] = risk_level

        # ----------------------------
        # Missing Clauses
        # ----------------------------

        missing = []

        if len(result["termination_clause"].strip()) == 0:
            missing.append("Termination")

        if len(result["confidentiality_clause"].strip()) == 0:
            missing.append("Confidentiality")

        if len(result["liability_clause"].strip()) == 0:
            missing.append("Liability")

        result["missing_clauses"] = missing

        # ----------------------------
        # Contract Health Score
        # ----------------------------

        health = 100

        health -= score * 8

        health -= len(missing) * 10

        if health < 0:
            health = 0

        result["health_score"] = health

        # ----------------------------
        # Confidence Score
        # ----------------------------

        confidence = 95

        if len(missing) > 0:
            confidence -= len(missing) * 4

        if score >= 8:
            confidence -= 5

        if confidence < 70:
            confidence = 70

        result["confidence"] = confidence

        # ----------------------------
        # Metadata
        # ----------------------------

        result["metadata"] = {

            "characters": len(contract_text),

            "words": len(contract_text.split()),

            "pages_estimated": max(
                1,
                len(contract_text) // 3000
            )

        }

        return result