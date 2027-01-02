from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful teacher."),
    ("human", "Explain {topic} to a {audience} in 2 sentences."),
])

model=ChatOpenAI(temperature=1,model='gpt-6-luna')

chain= prompt | model

response = chain.invoke({"topic": "Git branches", "audience": "beginner"})
print(response.content)