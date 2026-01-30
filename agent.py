from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from tools import tools

# Create the LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)

# Create the agent with tools
agent = create_react_agent(
    model=llm,
    tools=tools,
)

# Run the agent
if __name__ == "__main__":
    # Example: List files and read one
    response = agent.invoke(
        {"messages": [{"role": "user", "content": "List all available files and then read the india.md file"}]}
    )
    
    print("\n--- Final Answer ---")
    print(response["messages"][-1].content)