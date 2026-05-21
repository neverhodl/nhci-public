"""
NeverHodl™ NHCI — LangChain Agent Example
Requires: pip install langchain-core langchain-openai neverhodl

This creates an AI agent that can answer Bitcoin cycle questions
using real-time NHCI data.
"""

import sys
sys.path.insert(0, "../sdk/python")

from neverhodl import nhci_langchain_tool

# The tool is ready to use with any LangChain agent
tool = nhci_langchain_tool()

# Test it standalone
result = tool.run("")
print("=== NHCI Tool Output ===")
print(result)
print()

# Example with a full agent (uncomment if you have OPENAI_API_KEY set):
#
# from langchain_openai import ChatOpenAI
# from langchain.agents import AgentExecutor, create_tool_calling_agent
# from langchain_core.prompts import ChatPromptTemplate
#
# llm = ChatOpenAI(model="gpt-4o", temperature=0)
# tools = [nhci_langchain_tool()]
#
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a crypto market analyst. Use the NHCI tool for cycle data."),
#     ("human", "{input}"),
#     ("placeholder", "{agent_scratchpad}"),
# ])
#
# agent = create_tool_calling_agent(llm, tools, prompt)
# executor = AgentExecutor(agent=agent, tools=tools)
#
# response = executor.invoke({"input": "Where are we in the Bitcoin cycle right now?"})
# print(response["output"])
