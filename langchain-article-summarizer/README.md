# LangChain Article Summarizer

A simple LangChain project built to understand the fundamentals of building an LLM application using **LangChain, Groq, and LCEL (LangChain Expression Language)**.

The application takes a long article, sends it to an LLM with a structured prompt, and returns a concise one-sentence summary.

## Architecture

```text
Article
   │
   ▼
PromptTemplate
   │
   ▼
ChatGroq
   │
   ▼
openai/gpt-oss-20b
   │
   ▼
StrOutputParser
   │
   ▼
Summary
```

## What I Learned

This project demonstrates several fundamental LangChain concepts:

- Prompt templates
- LLM integration
- Groq integration
- Output parsing
- LCEL pipelines
- Chain execution with `.invoke()`
- Environment variable management
- Basic LLM application architecture

## Tech Stack

- Python
- LangChain
- LangChain Core
- LangChain Groq
- Groq API
- OpenAI GPT-OSS 20B
- python-dotenv

## Project Structure

```text
langChain/
│
├── langChain.py
├── .env
├── .gitignore
└── README.md
```

## How It Works

### 1. Load Environment Variables

The application uses `python-dotenv` to load the Groq API key from `.env`.

```python
import os
from dotenv import load_dotenv

load_dotenv()
```

The API key is stored in:

```text
GROQ_API_KEY=your_api_key_here
```

The API key is not hard-coded into the Python source code.

---

### 2. Initialize the LLM

The project uses LangChain's `ChatGroq` integration to communicate with the Groq API.

```python
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
)
```

`temperature=0` is used to make the output more deterministic for this summarization task.

---

### 3. Create a Prompt Template

Instead of manually constructing the prompt every time, the project uses a reusable `PromptTemplate`.

```python
template = """
Summarize the following article in 1 concise sentence:

{article}
"""

prompt = PromptTemplate.from_template(template)
```

The `{article}` placeholder is populated when the chain is invoked.

---

### 4. Create an Output Parser

The LLM returns a message object. `StrOutputParser` converts the result into a plain Python string.

```python
parser = StrOutputParser()
```

This makes the final result easy to print or use elsewhere in an application.

---

### 5. Build the LangChain Pipeline

The main LangChain concept demonstrated by this project is **LCEL**.

```python
chain = prompt | llm | parser
```

The pipe operator connects the components:

```text
PromptTemplate
      ↓
     LLM
      ↓
OutputParser
```

The output from each component becomes the input to the next component.

---

### 6. Execute the Chain

The chain is executed using `.invoke()`:

```python
summary = chain.invoke({
    "article": long_ahh_article
})
```

The article is inserted into the prompt, sent to the LLM, parsed into a string, and returned as the final summary.

---

## Example Input

The application contains an article explaining LangChain:

```text
LangChain is an open-source framework designed to simplify the process
of building applications with language models...
```

## Example Output

```text
LangChain is an open-source, modular framework that streamlines building
sophisticated language-model applications—such as chatbots and RAG systems—
by connecting LLMs to external data, enabling multi-step reasoning, and
providing tools for prompt management, output parsing, and agent orchestration.
```

## Demo/ Output

The application successfully generates a concise summary of the article using the LangChain pipeline.

![LangChain Article Summarizer Output](output/langchain-output.png)

## Installation

### 1. Create/activate your Python environment

Make sure you are using the Python environment where the project dependencies will be installed.

### 2. Install dependencies

```bash
python -m pip install langchain langchain-core langchain-groq python-dotenv
```

### 3. Configure the API key

Create a `.env` file:

```text
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file to Git.

### 4. Add `.env` to `.gitignore`

```text
.env
__pycache__/
```

### 5. Run the application

```bash
python langChain.py
```

## Important Note About the Model

The original tutorial used:

```text
llama-3.3-70b-versatile
```

and later:

```text
llama-3.1-8b-instant
```

Those models were not available to the Groq API key used for this project.

The available models were checked directly through the Groq API:

```python
from dotenv import load_dotenv
load_dotenv()

from groq import Groq

client = Groq()

print([m.id for m in client.models.list().data])
```

The project therefore uses:

```text
openai/gpt-oss-20b
```

This demonstrates an important practical lesson: **LLM model availability can change over time, so model names from older tutorials should not be assumed to still be available.**

## Key LangChain Concepts

### PromptTemplate

Creates reusable prompts with dynamic variables.

```python
prompt = PromptTemplate.from_template(template)
```

### ChatGroq

Provides a LangChain interface to Groq-hosted language models.

```python
llm = ChatGroq(...)
```

### StrOutputParser

Converts the model's response into a string.

```python
parser = StrOutputParser()
```

### LCEL

Connects LangChain components into a pipeline.

```python
chain = prompt | llm | parser
```

### invoke()

Executes the chain with input data.

```python
chain.invoke({
    "article": long_ahh_article
})
```

## What This Project Demonstrates

The project demonstrates the basic pattern used in many LLM applications:

```text
Input
  ↓
Prompt
  ↓
LLM
  ↓
Output Processing
  ↓
Final Result
```

This is intentionally a small project. The goal is to understand the fundamental LangChain abstractions before introducing more advanced concepts.

## Next Steps

The next stage of this learning project is to expand from a simple LLM chain into a **RAG application**.

Planned progression:

```text
1. Basic LLM Chain
        ↓
2. Prompt Templates
        ↓
3. LCEL
        ↓
4. Document Loading
        ↓
5. Document Chunking
        ↓
6. Embeddings
        ↓
7. Vector Database
        ↓
8. Retrieval
        ↓
9. RAG Pipeline
        ↓
10. Conversational RAG
        ↓
11. Tools
        ↓
12. Agents
        ↓
13. LangGraph
```

The long-term goal is to build a production-style **RAG showcase project** demonstrating practical AI engineering skills.

## Learning Goal

This repository is part of my journey toward becoming a **Full-Stack AI Engineer**.

The focus is not simply on using LangChain APIs, but on understanding the underlying concepts:

- How LLM applications are structured
- How prompts are constructed
- How components communicate with each other
- How LCEL pipelines work
- How LLMs integrate with external services
- How these concepts eventually lead to RAG and agentic AI systems

## Learning Reference:

- What is LangChain? (Explained In 2 minutes): https://youtu.be/vwlRzUddey4
