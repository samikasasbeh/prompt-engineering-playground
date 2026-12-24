<div align="center">

# Prompt Engineering Playground

**A personal project exploring prompt engineering and practical LLM workflows.**

![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![LangChain LCEL](https://img.shields.io/badge/LangChain-LCEL-1C3C3C?logo=langchain&logoColor=white)
![IBM watsonx.ai](https://img.shields.io/badge/LLM-IBM%20watsonx.ai-0F62FE)
![VS Code](https://img.shields.io/badge/Editor-VS%20Code-007ACC?logo=visualstudiocode&logoColor=white)

</div>

This project is a place to experiment with prompt design and reusable LLM workflows. It compares prompt strategies, builds chat templates, composes sequential and parallel chains with LangChain Expression Language (LCEL), and demonstrates common text tasks with IBM watsonx.ai.

## What's included

| Feature | What it does | Where to look |
| --- | --- | --- |
| Basic and zero-shot prompts | Runs direct instructions or classifies a review without examples. | [prompting.py](prompt_workbench/prompting.py) |
| One-shot and few-shot prompts | Uses one translation example or several intent-label examples to guide the response. | [prompting.py](prompt_workbench/prompting.py) |
| Reasoning and self-consistency exercises | Requests a brief solution outline or compares three independently generated responses. | [Prompt exercises](prompt_workbench/prompting.py) · [CLI comparison](prompt_workbench/cli.py) |
| Reusable prompt and output stages | Cleans inputs, formats chat messages, calls the model and extracts text. | [chains.py](prompt_workbench/chains.py) |
| Applied prompts | Provides summarization, source-grounded QA, classification, SQL drafting, role writing and review analysis. | [applications.py](prompt_workbench/applications.py) |
| Parallel workflow | Runs summary, sentiment and Spanish translation branches on the same text. | [`parallel` in applications.py](prompt_workbench/applications.py) |
| Model setup and previews | Configures watsonx.ai from environment variables and lets you preview examples without a model call. | [model.py](prompt_workbench/model.py) · [cli.py](prompt_workbench/cli.py) |

## How a request moves through the project

![Architecture diagram showing input normalization, prompt formatting, model invocation, output parsing, and parallel task branches](assets/prompt-workbench-flow.svg)

The normal path is **input → optional cleanup → prompt template → chat model → output parser**. In the parallel example, LCEL fans one input out to three independent prompt/model branches and returns a dictionary with all three outputs.

## Example gallery

| Run | What it demonstrates | Example input/output focus |
| --- | --- | --- |
| basic | Direct instruction | Continue a sentence with a short completion |
| zero-shot | Classification without demonstrations | Label a review as positive, mixed, or negative |
| one-shot | In-context learning with one example | Translate a new sentence by following an example |
| few-shot | In-context learning with several examples | Map a support message to an intent label |
| reasoning | Structured problem-solving instruction | Return a short outline and an answer |
| self-consistency | Repeated independent candidates | Compare three answers and inspect agreement |
| summary | Constrained summarization | Produce three concise bullets without added facts |
| qa | Grounded question answering | Answer from a supplied source or say it is unknown |
| classify | Output-constrained classification | Return one category from a supplied list |
| sql | Structured code drafting | Draft a read-only SQL query from a schema and task |
| role / review | Role and sentiment prompts | Adapt tone or extract evidence and caveats |
| parallel | Concurrent LCEL branches | Summarize, label sentiment, and translate one passage |

Each example has an editable prompt and a small default input in prompt_workbench/. Inputs are deliberately short so it is easy to compare prompt changes. The SQL example only drafts text; it never connects to or executes against a database.

## Run it in VS Code

### Requirements

- Python **3.11 or newer**
- VS Code with the Microsoft **Python** extension
- An IBM watsonx.ai project and API key for live model calls

### 1. Create a virtual environment

Open the project folder in VS Code, then run these commands in the integrated terminal:

~~~bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
~~~

On Windows PowerShell, activate the environment with:

~~~powershell
.venv\Scripts\Activate.ps1
~~~

If needed, choose **Command Palette → Python: Select Interpreter** and select the interpreter inside .venv.

### 2. Configure credentials

Copy .env.example to .env, then add the API key and project ID from your watsonx.ai project:

~~~env
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL_ID=ibm/granite-4-h-small
~~~

Change the service URL if your project is in another region. The .env file is ignored by Git. **Never commit a real API key.** Model access and charges depend on your IBM account and project.

### 3. Preview or run an example

Preview an example prompt without credentials or a network call:

~~~bash
python -m prompt_workbench --example few-shot --preview
~~~

Run an example against watsonx.ai after configuring .env:

~~~bash
python -m prompt_workbench --example zero-shot
python -m prompt_workbench --example summary
python -m prompt_workbench --example parallel
~~~

Use python -m prompt_workbench --help to see every example. In VS Code, the included Run and Debug configuration launches the parallel analysis workflow; change its --example argument to explore another case.

## Design notes

- **Zero-shot** supplies an instruction without task demonstrations. **One-shot** supplies one example; **few-shot** supplies several.
- A prompt template formats instructions and variables; it does not call the model by itself. The model runs in the next LCEL stage.
- The pipe operator composes sequential stages. RunnableParallel sends the same input to multiple branches and returns their results together.
- RunnableLambda is useful when a small Python transformation needs to participate as one stage in an LCEL sequence. Here it trims string inputs before prompt formatting.
- Self-consistency can expose agreement across repeated outputs, but agreement is not proof of correctness.
- Prompts are written to request concise, constrained outputs and to avoid unsupported claims where the task uses a source.

## Repository map

~~~text
.
├── .env.example                 # Safe credential template; no real secrets
├── .vscode/                     # Interpreter preference and Run configuration
├── assets/
│   └── prompt-workbench-flow.svg # Workflow diagram used above
├── prompt_workbench/
│   ├── applications.py          # Summary, QA, classification, SQL, review, parallel tasks
│   ├── chains.py                # Input cleanup and reusable LCEL composition
│   ├── cli.py                   # Example selection, previews, and invocation
│   ├── model.py                 # watsonx.ai configuration from environment variables
│   └── prompting.py             # Basic, zero-shot, one-shot, few-shot, and reasoning examples
└── pyproject.toml               # Package metadata and pinned dependencies
~~~

## Next experiments

1. Change one prompt instruction while holding the input constant, then compare the output.
2. Adjust temperature or max_new_tokens in prompt_workbench/model.py and note the effect.
3. Add a new branch to the parallel workflow and inspect the returned dictionary.
4. Change the source and question in the grounded QA example to test how it handles missing evidence.

## References

- [LangChain Expression Language](https://python.langchain.com/docs/concepts/lcel/)
- [LangChain prompt templates](https://python.langchain.com/docs/concepts/prompt_templates/)
- [LangChain IBM integration](https://docs.langchain.com/oss/python/integrations/providers/ibm)
- [IBM watsonx.ai Python SDK](https://ibm.github.io/watsonx-ai-python-sdk/)
