import os
import json
import time

from config import Config
from utils.preprocess import PDFPreprocessor
from services.contract_analyzer import ContractAnalyzer
from services.report_generator import ReportGenerator


class Pipeline:

    def __init__(self):

        self.analyzer = ContractAnalyzer()

        self.contract_folder = Config.CONTRACTS_PATH

        self.output_folder = os.path.join(
            Config.OUTPUT_PATH,
            "json"
        )

        os.makedirs(
            self.output_folder,
            exist_ok=True
        )

    def process_all(self):

        pdf_files = sorted(

            [

                file

                for file in os.listdir(
                    self.contract_folder
                )

                if file.endswith(".pdf")

            ]

        )

        print("=" * 70)
        print(f"Found {len(pdf_files)} PDF contracts")
        print("=" * 70)

        success = 0
        failed = 0

        for index, pdf in enumerate(pdf_files):

            print()
            print("-" * 60)
            print(
                f"[{index + 1}/{len(pdf_files)}] {pdf}"
            )
            print("-" * 60)

            pdf_path = os.path.join(
                self.contract_folder,
                pdf
            )

            try:

                contract_text = PDFPreprocessor.process_pdf(
                    pdf_path
                )

                result = self.analyzer.analyze(
                    contract_text
                )

                json_name = pdf.replace(
                    ".pdf",
                    ".json"
                )

                json_path = os.path.join(
                    self.output_folder,
                    json_name
                )

                with open(
                    json_path,
                    "w",
                    encoding="utf-8"
                ) as f:

                    json.dump(
                        result,
                        f,
                        indent=4,
                        ensure_ascii=False
                    )

                print("✅ Analysis Completed")

                success += 1

            except Exception as e:

                print("❌ Failed")
                print(e)

                failed += 1

            # Small delay to avoid API rate limits
            time.sleep(2)

        print()
        print("=" * 70)
        print("PIPELINE FINISHED")
        print("=" * 70)
        print(f"Successful : {success}")
        print(f"Failed     : {failed}")
        print("=" * 70)

        print()
        print("Generating CSV Report...")

        ReportGenerator.generate_csv()

        print("Generating JSON Summary...")

        ReportGenerator.generate_json_summary()

        print()
        print("All reports generated successfully.")


if __name__ == "__main__":

    Pipeline().process_all()