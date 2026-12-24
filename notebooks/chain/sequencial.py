from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_groq import ChatGroq

from notebooks.configs import API_KEY, MODEL

llm = ChatGroq(
    model=MODEL,
    api_key=API_KEY,
    temperature=0.5,
)


def tweet_splitter(input: str) -> list[str]:
    parts = input.split("\n")
    cleaned_elements = [part.strip() for part in parts if part.strip()]
    return cleaned_elements


def analysis_report(inputs: list[str]) -> dict:
    chars = [len(tweet) for tweet in inputs]
    report = {"tweets": inputs, "total_of_chars": chars}
    return report


system_prompt = """Você é um assistente especializado em criar conteúdo para o twitter e tem como objetivo \
criar os melhores tweets virar sobre o tema que o usuário te passar. Seja criativo e atenda ao padrão de 200 caracteres do \
twitter.
Orientação:
  - Crie apenas o número de tweets informado;
  - Separe cada um deles por uma quebra de linha.
"""

prompt_template = [
    ("system", system_prompt),
    ("human", "Crie um total de {publish_number} tweets sobre o tema {subject}."),
]

chat_prompt_template = ChatPromptTemplate(prompt_template)

chain = (
    chat_prompt_template
    | llm
    | StrOutputParser()
    | RunnableLambda(tweet_splitter)
    | RunnableLambda(analysis_report)
)

output = chain.invoke({"publish_number": 2, "subject": "LangGraph"})

print(output)


for i, (tweet, total_of_chars) in enumerate(
    zip(output["tweets"], output["total_of_chars"]), start=1
):
    print(f"Tweet {i}: {tweet}")
    print(f"Total de caracteres: {total_of_chars}")
    if total_of_chars > 200:
        print("Erro: O número de caracteres não deve exceder 200")
