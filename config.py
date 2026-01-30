import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# 1. Configure your API key
print(os.getenv("GROQ_API_KEY"))

# 2. Create the Groq LLM (chat model)
llm = ChatGroq(
    model="llama-3.1-70b-versatile",  # or another Groq model name
    temperature=0.2,
    max_tokens=512,
)

# 3. Simple call
response = llm.invoke([HumanMessage(content="Explain LangChain in one paragraph.")])

print(response.content)
