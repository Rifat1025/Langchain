from langchain_groq import ChatGroq
from langchain.text_splitter import  RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv


load_dotenv()
text="""
"In a distant future, humanity has spread across the stars, 
colonizing numerous planets and establishing a vast 
interstellar civilization. 
Amidst this backdrop, 
a young explorer named Aria embarks on a journey 
to uncover the secrets of an ancient alien artifact
 discovered on a remote planet."""

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)
chunks=text_splitter.split_text(text)

print(f"Number of chunks: {len(chunks)}")
print(chunks)