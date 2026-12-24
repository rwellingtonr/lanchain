from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_groq import ChatGroq

from notebooks.configs import API_KEY, MODEL

llm = ChatGroq(
    model=MODEL,
    api_key=API_KEY,
    temperature=0.2,
)

chat_prompt_template = ChatPromptTemplate(
    [
        (
            "system",
            "Você é um escritor especialista em análises de review de filmes de cinema",
        ),
        (
            "human",
            "Liste de forma estruturada os principais detalhes e pontos de vista apresentados na seguinte \
    review entregue pelo usuário, não invete nada apenas capture as principais informações apresentadas.\
    Review: {movie_review}",
        ),
    ]
)

positive_review = ChatPromptTemplate(
    [
        ("system", "Você é um analista crítico de filmes de cinema"),
        (
            "human",
            "Dados este review estruturado: {review}, liste os pontos positivos do filme",
        ),
    ]
)

positive_chain = positive_review | llm | StrOutputParser()

negative_review = ChatPromptTemplate(
    [
        ("system", "Você é um analista crítico de filmes de cinema"),
        (
            "human",
            "Dados este review estruturado: {review}, liste os pontos negativos do filme",
        ),
    ]
)

negative_chain = negative_review | llm | StrOutputParser()


def combine_analysis(input: dict) -> str:
    return f"Análise positiva:\n{input['positive']}\n\nAnálise negativa {input['negative']}"


chain = (
    chat_prompt_template
    | llm
    | StrOutputParser()
    | RunnableLambda(lambda x: {"review": x})
    | {"positive": positive_chain, "negative": negative_chain}  # Roda em paralelo
    | RunnableLambda(combine_analysis)
)

doomsday_review = """“Vingadores: Doomsday” tornou-se numa autêntica febre, que veio demonstrar o poder de um blockbuster para atrair pessoas para as salas de cinema, mesmo na semana do Natal. Com mais de $975 milhões arrecadados nos primeiros 4 dias, a Marval Studios conseguiu conquistar o interesse, mas após saírem das salas de cinema, os fãs estão de opinião dividida.

Após chegar com uma média de 48% na crítica do Rotten Tomatoes, o popular agregador, “Vingadores: Doomsday” tornou-se num dos piores filmes da Marvel Studios, mas continuou a descer ao longo destes dias. Atualmente, está com 39% na média da crítica, uma forte queda que o deixa ainda mais afastado do anterior pior resultado da Marvel (Ant-Man 3 com 46%).

A média da audiência é muito superior, mas também está a cair. “Vingadores: Doomsday” começou com uma média de 84% para a audiência, mas atualmente esse valor desceu para 82%. É uma pequena descida, tendo em conta que recebeu mais de 25 mil críticas da audiência, mas ainda assim uma descida.

No IMDB, “Vingadores: Doomsday” também está a descer na crítica da audiência. A sua média começou nos 7.1, mas desceu para os 6.7 ao longo deste primeiro fim de semana em exibição. É um valor muito acima do da crítica no Rotten Tomatoes, mas abaixo do valor da audiência nesse agregador."""

output = chain.invoke({"movie_review": doomsday_review})

print(output)
