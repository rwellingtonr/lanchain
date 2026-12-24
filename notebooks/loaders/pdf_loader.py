import os

from langchain_community.document_loaders import PyPDFLoader

pdf_dummy_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "dummy.pdf"))


pdf = PyPDFLoader(file_path=pdf_dummy_path)
pages_sync = pdf.load()

for element in pages_sync:
    print(f"Conteúdo: {element.page_content}")
    print(f"Metadados {element.metadata}")
