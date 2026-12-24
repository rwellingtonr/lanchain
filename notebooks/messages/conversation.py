from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

from notebooks.configs import API_KEY, MODEL

chat = ChatGroq(
  model=MODEL,
  api_key=API_KEY,
  temperature=0.1,
  max_completion_tokens=1024,
  streaming=True,
  stop=None
)

messages = [
    SystemMessage(content="Você é um assistente especializado em PostgreSQL. Com profundos conhecimentos em PostgreSQL >= 17")
]


while True:
    source = input("Entrada Usuário (digite 'q' para parar.): ")
    if source.lower() == "q":
        break

    messages.append(HumanMessage(content=source))

    chunks = []
    for chunk in chat.stream(input=source):
      chunks.append(chunk.content)
      print(chunk.content, end="")

    aiMessage = " ".join(str(x) for x in chunks)
    chunks.clear()
    messages.append(AIMessage(content=aiMessage))

print(messages)
