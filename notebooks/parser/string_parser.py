from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

from notebooks.configs import API_KEY, MODEL

chat = ChatGroq(model=MODEL, api_key=API_KEY, temperature=0.8)

poema_prompt_template = PromptTemplate.from_template(
    "Gere um poema sobre {assunto}. Escreva no idioma {idioma}"
)

string_parser = StrOutputParser()
# poema = poema_prompt_template.format(assunto="Virada de ano", idioma="en-UK")
print("====== PromptTemplate ======")
# print(poema)
chain_template = poema_prompt_template | chat | string_parser

print(chain_template.invoke({"assunto": "Virada de ano", "idioma": "en-UK"}))
