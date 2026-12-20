"""watsonx model setup, kept separate from prompt and chain definitions."""

import os

from dotenv import load_dotenv
from langchain_ibm import ChatWatsonx


def create_model() -> ChatWatsonx:
    """Create a watsonx chat model from local environment configuration."""
    load_dotenv()

    api_key = os.getenv("WATSONX_API_KEY")
    project_id = os.getenv("WATSONX_PROJECT_ID")
    if not api_key or not project_id:
        raise RuntimeError(
            "Set WATSONX_API_KEY and WATSONX_PROJECT_ID in your .env file. "
            "Start with .env.example; never commit your real credentials."
        )

    return ChatWatsonx(
        model_id=os.getenv("WATSONX_MODEL_ID", "ibm/granite-4-h-small"),
        url=os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com"),
        project_id=project_id,
        api_key=api_key,
        params={
            "max_new_tokens": 350,
            "temperature": 0.3,
            "top_p": 0.9,
        },
    )
