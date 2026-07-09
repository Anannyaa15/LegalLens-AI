import os
import json
import pandas as pd

from config import Config


class ReportGenerator:

    @staticmethod
    def generate_csv():

        json_folder = os.path.join(
            Config.OUTPUT_PATH,
            "json"
        )

        if not os.path.exists(json_folder):

            raise Exception(
                "JSON folder not found."
            )

        rows = []

        json_files = sorted(

            [

                file

                for file in os.listdir(json_folder)

                if file.endswith(".json")

            ]

        )

        for file in json_files:

            path = os.path.join(

                json_folder,

                file

            )

            with open(

                path,

                "r",

                encoding="utf-8"

            ) as f:

                data = json.load(f)

            metadata = data.get(

                "metadata",

                {}

            )

            rows.append(

                {

                    "Contract":

                        file.replace(

                            ".json",

                            ".pdf"

                        ),

                    "Risk Score":

                        data.get(

                            "risk_score",

                            ""

                        ),

                    "Risk Level":

                        data.get(

                            "risk_level",

                            ""

                        ),

                    "Health Score":

                        data.get(

                            "health_score",

                            ""

                        ),

                    "Confidence":

                        data.get(

                            "confidence",

                            ""

                        ),

                    "Summary":

                        data.get(

                            "summary",

                            ""

                        ),

                    "Termination Clause":

                        data.get(

                            "termination_clause",

                            ""

                        ),

                    "Confidentiality Clause":

                        data.get(

                            "confidentiality_clause",

                            ""

                        ),

                    "Liability Clause":

                        data.get(

                            "liability_clause",

                            ""

                        ),

                    "Risk Flags":

                        ", ".join(

                            data.get(

                                "risk_flags",

                                []

                            )

                        ),

                    "Missing Clauses":

                        ", ".join(

                            data.get(

                                "missing_clauses",

                                []

                            )

                        ),

                    "Suggestions":

                        " | ".join(

                            data.get(

                                "suggestions",

                                []

                            )

                        ),

                    "Characters":

                        metadata.get(

                            "characters",

                            ""

                        ),

                    "Words":

                        metadata.get(

                            "words",

                            ""

                        ),

                    "Estimated Pages":

                        metadata.get(

                            "pages_estimated",

                            ""

                        )

                }

            )

        dataframe = pd.DataFrame(rows)

        csv_path = os.path.join(

            Config.OUTPUT_PATH,

            "contract_analysis.csv"

        )

        dataframe.to_csv(

            csv_path,

            index=False,

            encoding="utf-8-sig"

        )

        print()

        print("=" * 60)

        print("CSV REPORT GENERATED")

        print(csv_path)

        print("=" * 60)

        print()

        return csv_path


    @staticmethod
    def generate_json_summary():

        json_folder = os.path.join(

            Config.OUTPUT_PATH,

            "json"

        )

        summary = []

        for file in sorted(

            os.listdir(json_folder)

        ):

            if not file.endswith(".json"):

                continue

            with open(

                os.path.join(

                    json_folder,

                    file

                ),

                "r",

                encoding="utf-8"

            ) as f:

                data = json.load(f)

            summary.append(

                {

                    "contract":

                        file,

                    "risk":

                        data.get(

                            "risk_score"

                        ),

                    "health":

                        data.get(

                            "health_score"

                        ),

                    "confidence":

                        data.get(

                            "confidence"

                        )

                }

            )

        output = os.path.join(

            Config.OUTPUT_PATH,

            "summary.json"

        )

        with open(

            output,

            "w",

            encoding="utf-8"

        ) as f:

            json.dump(

                summary,

                f,

                indent=4

            )

        return output