from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

load_dotenv()

model=ChatGroq(model="llama-3.1-8b-instant")

prompt=PromptTemplate(
    input_variables=["topic"],
    template="Write a 5 line poem on {topic}"
)

chain=LLMChain(llm=model,prompt=prompt)

topic=" Lionel messi"

result=chain.run(topic)

print(result)
