import os

from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]

from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(

    model="llama-3.3-70b-versatile",

    temperature=0,

    api_key=os.getenv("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")
)