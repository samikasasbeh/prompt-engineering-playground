"""Prompt-template applications composed with LCEL."""

from langchain_core.runnables import RunnableParallel

from prompt_workbench.chains import text_chain


def build_application(name: str, model):
    """Create a focused text application or a parallel analysis workflow."""
    if name == "summary":
        return text_chain(
            "Summarize faithfully. Use three concise bullet points and do not add facts.",
            "Text:\n{text}",
            model,
        )

    if name == "qa":
        return text_chain(
            "Answer using only the supplied source. If it does not contain the answer, "
            "say: I don't know from the provided source.",
            """Source:
{context}

Question: {question}
Answer:""",
            model,
        )

    if name == "classify":
        return text_chain(
            "Choose exactly one category from the supplied list. Return the category only.",
            "Text: {text}\nCategories: {categories}\nCategory:",
            model,
        )

    if name == "sql":
        return text_chain(
            "Draft a read-only SQL query for the described schema and task. Do not execute it. "
            "If a required column or table is unclear, state the assumption as a SQL comment.",
            """Schema:
{schema}

Task: {task}
SQL draft:""",
            model,
        )

    if name == "role":
        return text_chain(
            "Adopt the requested role and tone while staying helpful and clear.",
            "Role: {role}\nTone: {tone}\nUser request: {request}\nResponse:",
            model,
        )

    if name == "review":
        return text_chain(
            "Analyze the product review. Return sentiment, two evidence phrases, and one caveat. "
            "Do not infer facts that the review does not state.",
            "Product review:\n{text}",
            model,
        )

    if name == "parallel":
        shared = "{text}"
        return RunnableParallel(
            summary=text_chain(
                "Summarize the text in one sentence.", f"Text: {shared}", model
            ),
            sentiment=text_chain(
                "Label the sentiment positive, mixed, or negative. Return one label.",
                f"Text: {shared}",
                model,
            ),
            spanish_translation=text_chain(
                "Translate the text into natural Spanish. Return only the translation.",
                f"Text: {shared}",
                model,
            ),
        )

    raise ValueError(f"Unknown application: {name}")


def application_preview(name: str) -> str:
    """Return a readable prompt skeleton without calling a model."""
    previews = {
        "summary": "Summarize faithfully in three bullets: {text}",
        "qa": "Answer from {context}; if unsupported, say you do not know. Question: {question}",
        "classify": "Choose one of {categories} for this text: {text}",
        "sql": "Draft a read-only SQL query for schema {schema} and task {task}",
        "role": "Respond as {role} in a {tone} tone to: {request}",
        "review": "Analyze sentiment, evidence, and one caveat: {text}",
        "parallel": "Run summary, sentiment, and Spanish translation branches on the same text.",
    }
    return previews[name]
