"""Small prompt experiments, written as editable examples."""

from prompt_workbench.chains import text_chain


def build_prompt_experiment(kind: str, model):
    """Return an LCEL chain for a basic or in-context prompt experiment."""
    if kind == "basic":
        return text_chain(
            "Continue the sentence naturally in one or two sentences.",
            "{seed}",
            model,
        )

    if kind == "zero-shot":
        return text_chain(
            "Classify the review using only the requested labels. Return one label.",
            "Review: {review}\nLabels: positive, mixed, negative\nLabel:",
            model,
        )

    if kind == "one-shot":
        return text_chain(
            "Translate English to French. Follow the single example's format.",
            "Example\nEnglish: The train is late.\nFrench: Le train est en retard.\n\n"
            "Now translate:\nEnglish: {sentence}\nFrench:",
            model,
        )

    if kind == "few-shot":
        return text_chain(
            "Classify each short message by intent. Return only the intent label.",
            "Examples\nMessage: Where is my order?\nIntent: order_status\n\n"
            "Message: I need to change my password.\nIntent: account_help\n\n"
            "Message: Please cancel my subscription.\nIntent: cancellation\n\n"
            "New message: {message}\nIntent:",
            model,
        )

    if kind == "reasoning":
        return text_chain(
            "Solve the problem carefully. Give a brief solution outline and then a final answer.",
            "Problem: A library had 48 books on a cart. It shelved 19 and received 12 more. "
            "How many books are on the cart now?\n\nSolution outline and answer:",
            model,
        )

    if kind == "self-consistency":
        return text_chain(
            "Solve the arithmetic problem. Give a brief calculation and one final number.",
            "A delivery starts with 36 boxes, drops off 11, then picks up 8. "
            "How many boxes are on the delivery vehicle?",
            model,
        )

    raise ValueError(f"Unknown prompting experiment: {kind}")


def prompt_preview(kind: str) -> str:
    """Return the authored instruction for a selected prompt experiment."""
    templates = {
        "basic": "Continue the sentence naturally: {seed}",
        "zero-shot": "Classify this review as positive, mixed, or negative. Return one label: {review}",
        "one-shot": "Follow one English-to-French example, then translate: {sentence}",
        "few-shot": "Use three message-to-intent examples, then classify: {message}",
        "reasoning": "Solve a short arithmetic word problem; return a brief outline and final answer.",
        "self-consistency": "Solve one arithmetic problem; the CLI repeats the question for comparison.",
    }
    return templates[kind]
