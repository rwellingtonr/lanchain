from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

from notebooks.configs import API_KEY, MODEL

chat = ChatGroq(model=MODEL, api_key=API_KEY, temperature=0.5)

messages = [
			 SystemMessage(content="Você é um especialista em astrofísica."),
			 HumanMessage(content="Qual a distancia do sol até a terra?"),
			 AIMessage(content="O Sol está a 49.600.000 km de distância da Terra."),
			 HumanMessage(content="E a distância da terra até marte?"),
]

resposta = chat.invoke(messages)
print(resposta.content)
