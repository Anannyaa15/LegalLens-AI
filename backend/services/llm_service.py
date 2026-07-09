import json
import re
import time

import google.generativeai as genai

from config import Config


class LLMService:

    def __init__(self):

        genai.configure(
            api_key=Config.GEMINI_API_KEY
        )

        self.model = genai.GenerativeModel(
            Config.MODEL_NAME
        )

    def _clean_response(self, response_text: str):

        response_text = response_text.replace(
            "```json",
            ""
        )

        response_text = response_text.replace(
            "```",
            ""
        )

        response_text = response_text.strip()

        return response_text

    def generate_json(
        self,
        prompt: str,
        retries: int = 3
    ):

        last_error = None

        for attempt in range(retries):

            try:

                response = self.model.generate_content(
                    prompt
                )

                cleaned = self._clean_response(
                    response.text
                )

                return json.loads(cleaned)

            except Exception as e:

                last_error = e

                time.sleep(2)

        raise Exception(
            f"Gemini JSON Generation Failed : {last_error}"
        )

    def generate_text(
        self,
        prompt: str,
        retries: int = 3
    ):

        last_error = None

        for attempt in range(retries):

            try:

                response = self.model.generate_content(
                    prompt
                )

                return response.text.strip()

            except Exception as e:

                last_error = e

                time.sleep(2)

        raise Exception(
            f"Gemini Text Generation Failed : {last_error}"
        )

    def extract_json(
        self,
        prompt: str
    ):

        result = self.generate_json(prompt)

        required = {

            "summary": "",

            "termination_clause": "",

            "confidentiality_clause": "",

            "liability_clause": "",

            "risk_score": 0,

            "risk_flags": [],

            "plain_english_explanation": "",

            "suggestions": []

        }

        for key in required:

            if key not in result:

                result[key] = required[key]

        try:

            result["risk_score"] = int(
                result["risk_score"]
            )

        except:

            result["risk_score"] = 5

        if not isinstance(
            result["risk_flags"],
            list
        ):

            result["risk_flags"] = []

        if not isinstance(
            result["suggestions"],
            list
        ):

            result["suggestions"] = []

        return result