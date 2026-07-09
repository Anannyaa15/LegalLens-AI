import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Gemini
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")

    # Paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    PROJECT_ROOT = os.path.dirname(BASE_DIR)

    CONTRACTS_PATH = os.path.join(
        PROJECT_ROOT,
        "data",
        "contracts"
    )

    OUTPUT_PATH = os.path.join(
        PROJECT_ROOT,
        "outputs"
    )

    REPORTS_PATH = os.path.join(
        OUTPUT_PATH,
        "reports"
    )

    EMBEDDING_PATH = os.path.join(
        OUTPUT_PATH,
        "embeddings"
    )

    os.makedirs(OUTPUT_PATH, exist_ok=True)
    os.makedirs(REPORTS_PATH, exist_ok=True)
    os.makedirs(EMBEDDING_PATH, exist_ok=True)