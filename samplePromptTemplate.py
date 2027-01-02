
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

prompt_template= PromptTemplate.from_template(
    "Tell me a joke about {topic} and one joke about {animal}"
)

# with '.format' the inputs are in key = value format, the response here is plain string
prompt=prompt_template.format(topic= "cow",animal="turkey")

# with '.invoke' it is in dictionary , response here is StringPromptValue

#prompt=prompt_template.invoke({"topic":"cow","animal":"turkey"})

model=ChatOpenAI(temperature=1,model='gpt-6-luna')

response=model.invoke(prompt)

print(" the response is ",response.content)


