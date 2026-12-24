from langchain_core.messages import HumanMessage
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
    PromptTemplate,
)
from langchain_groq import ChatGroq

from notebooks.configs import API_KEY, MODEL

chat = ChatGroq(model=MODEL, api_key=API_KEY, temperature=0.8)

poema_prompt_template = PromptTemplate.from_template(
    "Gere um poema sobre {assunto}. Escreva no idioma {idioma}"
)
# poema = poema_prompt_template.format(assunto="Virada de ano", idioma="en-UK")
print("====== PromptTemplate ======")
# print(poema)
chain_template = poema_prompt_template | chat

print(chain_template.invoke({"assunto": "Virada de ano", "idioma": "en-UK"}).content)


chat_template = ChatPromptTemplate(
    [
        ("system", "You are a helpful AI bot. Your name is {name}."),
        ("human", "Hello, how are you doing?"),
        ("ai", "I'm doing well, thanks!"),
        ("human", "{user_input}"),
    ]
)
chat_model = chat_template | chat
chat_value = chat_model.invoke({"name": "Bob", "user_input": "What is your name?"})
print("====== ChatPromptTemplate ======")
print(chat_value.content)


print("====== Message Placeholder ======")

chat_with_message_placeholder = ChatPromptTemplate(
    [
        ("system", "Você é um especialista em poemas do período pós-moderno"),
        MessagesPlaceholder("user_message"),
    ]
)

replaced_message = chat_with_message_placeholder.format(
    user_message=[HumanMessage("Crie um poema simples de 5 linhas")]
)
print(chat.invoke(replaced_message).content)
