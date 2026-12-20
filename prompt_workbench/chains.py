"""Reusable LCEL building blocks used by the examples."""

from collections.abc import Mapping
from typing import Any

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda


def clean_inputs(value: Any) -> Any:
    """Trim string values while preserving the original input shape."""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, Mapping):
        return {
            key: item.strip() if isinstance(item, str) else item
            for key, item in value.items()
        }
    return value


def text_chain(
    system_instruction: str,
    user_template: str,
    model: Any,
):
    """Build a small sequential chain: normalize → prompt → model → text."""
    prompt = ChatPromptTemplate.from_messages(
        [("system", system_instruction), ("human", user_template)]
    )
    return RunnableLambda(clean_inputs) | prompt | model | StrOutputParser()
