import os
from pathlib import Path
from dotenv import load_dotenv
 
# Carrega as variáveis do arquivo .env
load_dotenv()

from langchain_openai import ChatOpenAI

# print(os.getenv("OPENAI_API_KEY"))
model = ChatOpenAI(model="gpt-4.1", api_key=os.getenv("OPENAI_API_KEY"))

response = model.invoke("Where is statue of liberty?")
print(response.content)