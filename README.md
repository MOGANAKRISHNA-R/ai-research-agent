# AI Research Agent

An autonomous AI agent built using **LangChain**, **OpenAI GPT**, and the **ReAct (Reason + Act)** pattern. The agent can search the web for real-time information and summarize results — all through multi-turn conversation with memory.

---

## Features

- **ReAct Pattern** — Agent reasons step-by-step before taking action
- **Web Search Tool** — Searches the internet using DuckDuckGo (no API key needed)
- **Summarizer Tool** — Summarizes long content into concise points using GPT
- **Conversation Memory** — Remembers previous messages for multi-turn queries
- **OpenAI Function Calling** — Agent dynamically selects the right tool based on context

---

## Tech Stack

| Component | Technology |
|---|---|
| LLM | OpenAI GPT-3.5-turbo |
| Agent Framework | LangChain |
| Agent Pattern | ReAct (Reason + Act) |
| Search Tool | DuckDuckGo Search |
| Memory | ConversationBufferMemory |
| Language | Python |

---

## Project Structure

```
ai-research-agent/
├── agent.py          # Main agent logic
├── requirements.txt  # Dependencies
├── .env.example      # Environment variable template
├── .gitignore
└── README.md
```

---

## Setup and Installation

### 1. Clone the repository
```bash
git clone https://github.com/MOGANAKRISHNA-R/ai-research-agent.git
cd ai-research-agent
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
```
Open `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### 5. Run the agent
```bash
python agent.py
```

---

## How It Works

The agent uses the **ReAct (Reason + Act)** pattern:

```
User Query
    ↓
Agent THINKS   →  "I need to search for this"
    ↓
Agent ACTS     →  Calls Web Search Tool
    ↓
Agent OBSERVES →  Gets search results
    ↓
Agent THINKS   →  "I should summarize this"
    ↓
Agent ACTS     →  Calls Summarizer Tool
    ↓
Final Answer   →  Returned to user
```

---

## Example Output

```
Query: What is LangChain and what is it used for?

> Entering new AgentExecutor chain...
Thought: I should search for information about LangChain
Action: Web Search
Action Input: What is LangChain used for
Observation: LangChain is a framework for building applications powered by LLMs...
Thought: I now have enough information to answer
Final Answer: LangChain is a framework that helps developers build AI-powered applications...
```

---

## Author

**Mogana Krishna R**
- GitHub: [MOGANAKRISHNA-R](https://github.com/MOGANAKRISHNA-R)
- LinkedIn: [Mogana Krishna](https://www.linkedin.com/in/mogana-krishna-148b94301)
- LeetCode: [MoganKrishna_R](https://leetcode.com/u/MoganKrishna_R/)
