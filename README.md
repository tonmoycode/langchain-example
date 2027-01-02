# langchain-example

# First example "samplePromptTemplate.py" is of using a simple prompt Template

- run using uv run samplePromtTemplate.py

- template could be PromptTemplate
  - you can either call '.format' on promt_template to bind the input parameter
  - you can call '.invoke' on promt_template to bind the input parameter
    prompt_template= PromptTemplate.from_template()
- template could be ChatPromptTemplate , pick this one, good for Chat conversation
  - you can specify role like 'system', 'Human'
  - it useses 'from_message' instead of 'from_template'

  prompt = ChatPromptTemplate.from_messages([
  ("system", "You are a helpful teacher who explains things to a {audience}."),
  ("human", "Explain {topic} in 2 sentences.")])

- the above could be used together with chain in langchain
  - chain = prompt | model
  - response = chain.invoke({"topic": "cow"}) # here we call invoke on the chain and pass input
  - in the non chain way the 'invoke' or 'format' was called on promptTemplate and passed input
  - then another invoke was called on model to get response

# Second example shows the sample useage using ChatPromptTemplate

- run using uv run sampleChatPromtTemplate.py

# Third example shows the sample usage using langcgain chain

- run using uv run sampleChainPromtTemplate.py

# TO DO example here is to use a prompt templete and run a langchain chain to summazire a long text.
