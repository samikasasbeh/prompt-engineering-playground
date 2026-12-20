"""Command-line entry point for the prompt examples."""

import argparse
from collections import Counter

from prompt_workbench.applications import application_preview, build_application
from prompt_workbench.model import create_model
from prompt_workbench.prompting import build_prompt_experiment, prompt_preview


DEFAULT_INPUTS = {
    "basic": {"seed": "A small robot rolled into the garden and"},
    "zero-shot": {"review": "The battery lasts all day, but the case feels fragile."},
    "one-shot": {"sentence": "The meeting starts at nine."},
    "few-shot": {"message": "Can you tell me when my package will arrive?"},
    "reasoning": {},
    "self-consistency": {},
    "summary": {
        "text": "A neighborhood library extended its evening hours this spring. "
        "Visitors can now borrow laptops and join weekly digital-skills workshops."
    },
    "qa": {
        "context": "The community garden is open from 8 a.m. to 6 p.m. every day.",
        "question": "When does the garden close?",
    },
    "classify": {
        "text": "A short review describing a live concert and its performers.",
        "categories": "Entertainment, Food, Technology, Literature",
    },
    "sql": {
        "schema": "customers(id, name, email); purchases(customer_id, purchase_date)",
        "task": "Return names and email addresses of customers with a purchase in the last 30 days.",
    },
    "role": {
        "role": "a patient study coach",
        "tone": "encouraging and practical",
        "request": "Help me plan two focused study sessions this week.",
    },
    "review": {
        "text": "Setup took five minutes and the display is clear. The stand wobbles on my desk, though."
    },
    "parallel": {
        "text": "The public library added weekend hours and opened a quiet study room. "
        "Students can reserve a desk online."
    },
}

PROMPTING_EXAMPLES = {"basic", "zero-shot", "one-shot", "few-shot", "reasoning", "self-consistency"}
APPLICATION_EXAMPLES = {"summary", "qa", "classify", "sql", "role", "review", "parallel"}


def parse_args():
    choices = sorted(PROMPTING_EXAMPLES | APPLICATION_EXAMPLES)
    parser = argparse.ArgumentParser(
        description="Explore prompt designs and LCEL workflows with watsonx.ai."
    )
    parser.add_argument("--example", choices=choices, default="parallel")
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Print the prompt idea without loading credentials or calling a model.",
    )
    return parser.parse_args()


def run():
    args = parse_args()
    name = args.example

    if args.preview:
        preview = prompt_preview(name) if name in PROMPTING_EXAMPLES else application_preview(name)
        print(f"Prompt preview — {name}\n\n{preview}")
        return

    model = create_model()
    values = DEFAULT_INPUTS[name]
    if name in PROMPTING_EXAMPLES:
        chain = build_prompt_experiment(name, model)
        if name == "self-consistency":
            candidates = [chain.invoke(values) for _ in range(3)]
            print("Independent candidate responses:")
            for index, candidate in enumerate(candidates, start=1):
                print(f"{index}. {candidate.strip()}")
            print("\nCompare the candidates. Repeated agreement is a signal to inspect, not proof.")
            counts = Counter(candidate.strip().lower() for candidate in candidates)
            print(f"Most common exact response appeared {counts.most_common(1)[0][1]} time(s).")
            return
    else:
        chain = build_application(name, model)

    print(f"Example: {name}\n")
    print(chain.invoke(values))
