from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field

from notebooks.configs import API_KEY, MODEL

chat = ChatGroq(model=MODEL, api_key=API_KEY, temperature=0.8)


class Route(BaseModel):
    option: int = Field(description="Rota escolhida")
    thoughts: str = Field(
        description="Campo para o pensamento que levou a decisão da rota escolhida"
    )


pydantic_output_parser = PydanticOutputParser(pydantic_object=Route)

prompt_template = ChatPromptTemplate(
    [
        (
            "system",
            "Se a pergunta do usuário for relacionada ao setor financeiro, a escolha deve de ser 1, caso contrário a escolha pode ser qualquer número inteiro maior do que 1 \n{format_instructions}\n Pergunta do usuário: {user_question}",
        )
    ],
    partial_variables={
        "format_instructions": pydantic_output_parser.get_format_instructions()
    },
)


pydantic_chain = prompt_template | chat | pydantic_output_parser

pydantic_output = pydantic_chain.invoke(
    {"user_question": "me diga quanto está o valor do dollar."}
)

print("--" * 50)
print(pydantic_output)
print("--" * 50)


json_output_parser = JsonOutputParser(pydantic_object=Route)
json_chain = prompt_template | chat | json_output_parser
json_output = json_chain.invoke(
    {"user_question": "me diga quanto está o valor do euro."}
)

print("--" * 50)
print(json_output)
print("--" * 50)
