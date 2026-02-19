import asyncio
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import ToolNode
from langgraph.graph import StateGraph,MessagesState,END



load_dotenv()

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

async def main():
    client = MultiServerMCPClient(
        {
            "crypto": {
                "command": "python",
                "args": ["/home/krishnapratap-singh-thakur/Desktop/ai_agents/mcp_server/server.py"],
                "transport": "stdio"
            }
        }
    )
    
    tools = await client.get_tools()
    print("Available tools:", [tool.name for tool in tools])

    def should_continue(state: MessagesState) -> bool:
        last_message=state["messages"][-1]
        if hasattr(last_message,"tool_calls") and last_message.tool_calls:
            return "tools"
        return END
    
    def call_llm(state:MessagesState):
        response=llm.bind_tools(tools).invoke(state["messages"])
        return {"messages": [response]}
    
    
    tool_node=ToolNode(tools)

    graph= StateGraph(MessagesState)

    graph.add_node('llm',call_llm)
    graph.add_node("tools",tool_node)

    graph.set_entry_point("llm")
    graph.add_conditional_edges("llm",should_continue)
    graph.add_edge("tools","llm")

    app=graph.compile()

    response = await app.ainvoke(
    {"messages": [{"role": "user", "content": "What is the current price of bitcoin and ethereum?"}]}
    )

    for message in response["messages"]:
        if hasattr(message,"content") and message.content:
            print(f"\n{message.__class__.__name__}: {message.content}")







    


    



if __name__=="__main__":
    asyncio.run(main())