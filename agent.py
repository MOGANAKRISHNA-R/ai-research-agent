from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool
from langchain.memory import ConversationBufferMemory
from langchain import hub
import os

# ── LLM Setup ──────────────────────────────────────────────────────────────
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

# ── Tools ───────────────────────────────────────────────────────────────────
search = DuckDuckGoSearchRun()

def summarize_text(text: str) -> str:
    """Summarizes a given block of text using the LLM."""
    response = llm.invoke(f"Summarize the following in 3-4 clear sentences:\n\n{text}")
    return response.content

search_tool = Tool(
    name="Web Search",
    func=search.run,
    description="Useful for searching the internet for current information, news, or facts about any topic."
)

summarize_tool = Tool(
    name="Summarizer",
    func=summarize_text,
    description="Useful for summarizing long pieces of text into concise, clear points."
)

tools = [search_tool, summarize_tool]

# ── Memory ───────────────────────────────────────────────────────────────────
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# ── Agent Setup (ReAct Pattern) ──────────────────────────────────────────────
prompt = hub.pull("hwchase17/react")

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=5
)

# ── Run ──────────────────────────────────────────────────────────────────────
def run_agent(query: str) -> str:
    """Run the AI Research Agent with a given query."""
    print(f"\n{'='*60}")
    print(f"Query: {query}")
    print(f"{'='*60}\n")
    result = agent_executor.invoke({"input": query})
    return result["output"]


if __name__ == "__main__":
    # Example multi-turn conversation
    queries = [
        "What is LangChain and what is it used for?",
        "Can you summarize what you just told me about it?"
    ]

    for query in queries:
        answer = run_agent(query)
        print(f"\nAgent Response:\n{answer}\n")
