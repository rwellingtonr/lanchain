import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


api_key = os.getenv("GROQ_API_KEY")
model = str(os.getenv("GROQ_MODEL"))


llm = ChatGroq(
  api_key=api_key,
  model=model,
  temperature=0.5
)

response = llm.invoke("Se eu digo PING, você diz...")
print(response.content)
