import os

os.environ["USER_AGENT"] = "MyLangChainBot/1.0"

from langchain_community.document_loaders import WebBaseLoader

page_url = "https://reference.langchain.com/python/langchain-community/document_loaders/web_base/WebBaseLoader"
web_loader = WebBaseLoader(web_paths=[page_url])
loader = web_loader.load()

for element in loader:
    print(f"Conteúdo: {element.page_content}")
    print(f"Metadados {element.metadata}")
