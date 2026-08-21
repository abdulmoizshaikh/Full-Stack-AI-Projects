import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
)

# Create the prompt template
template = """
Summarize the following article in 1 concise sentence:

{article}
"""

prompt = PromptTemplate.from_template(template)


# Output parser
parser = StrOutputParser()


# Create the chain
chain = prompt | llm | parser


# Article to summarize
long_ahh_article = """
LangChain is an open-source framework designed to simplify the process
of building applications with language models. It enables developers
to connect LLMs with external data sources, create multi-step reasoning
chains, and manage conversations.

By integrating tools like APIs, document loaders, and vector stores,
LangChain supports advanced applications such as chatbots and RAG
systems. Its modular architecture allows developers to compose complex
workflows while keeping the system flexible and maintainable.

LangChain also provides utilities for prompt management, output parsing,
and agent orchestration, making it easier to build applications that
reason over structured and unstructured data.

Overall, LangChain empowers developers to create sophisticated
language-powered applications with less code and a modular architecture.
"""


# Invoke the chain
summary = chain.invoke({"article": long_ahh_article})


# Print the result
print(summary)
