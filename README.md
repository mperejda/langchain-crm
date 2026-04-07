# LangChain Agentic CRM Assistant

A conversational CRM assistant built with **LangChain** — a direct Python equivalent of the [Semantic Kernel CRM](https://github.com/mperejda/agentic-crm-sk) built in C#.

## What It Demonstrates

| Concept | Semantic Kernel (C#) | LangChain (Python) |
|---|---|---|
| LLM wrapper | `Kernel` + `OpenAIChatCompletion` | `ChatOpenAI` |
| Plugins/Tools | `[KernelFunction]` methods | `@tool` decorated functions |
| Function calling | `FunctionChoiceBehavior.Auto` | `create_openai_tools_agent` |
| Chat memory | `List<ChatMessageContent>` | `ConversationBufferMemory` |
| RAG-lite KB | `KnowledgeBasePlugin.cs` | `knowledge_base.py` |
| Persistence | `contacts.json` | `contacts.json` |
| Orchestration | `SimpleAgent.cs` | `agent.py` |
| System prompt | `prompts/skprompt` | `prompts/system_prompt.txt` |

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your API key
```bash
export OPENAI_API_KEY=your-key-here
```

### 3. Run CLI
```bash
python main.py
```

### 4. Run API server (optional)
```bash
uvicorn api:app --reload
# Then POST to http://localhost:8000/chat
```

---

## Features to Demo

### Memory
```
You: Add Sarah Connor as a lead
You: Actually, update Sarah's email to sarah@skynet.com
You: Search for Sarah and show me her record
```

### RAG (Knowledge Base)
```
You: What is our follow-up policy?
You: How do I qualify a lead?
You: What are the rules for closing deals over $10k?
```

### Multi-step reasoning
```
You: Search for Alice Smith and update her notes with our follow-up policy
You: List all leads and tell me which ones need follow-up
```

### CRUD operations
```
You: List all contacts
You: Show me all prospects
You: Update Bob Johnson's status to prospect
You: Delete the contact named Bob
```

---

## Project Structure

```
langchain-crm/
├── main.py              # CLI entry point
├── agent.py             # LangChain agent orchestration (SimpleAgent equivalent)
├── crm_service.py       # CRM CRUD operations (CrmService equivalent)
├── knowledge_base.py    # Policy search (KnowledgeBasePlugin equivalent)
├── api.py               # FastAPI REST server
├── tools/
│   └── crm_tools.py     # @tool functions exposed to the agent
├── prompts/
│   └── system_prompt.txt
├── data/
│   └── contacts.json    # Persistent contact store
└── requirements.txt
```

---

## Extending This Project

### Add vector search (real RAG)
```bash
pip install faiss-cpu langchain-community
```
Replace `knowledge_base.py` with a FAISS or Chroma vector store using `OpenAIEmbeddings`.

### Add streaming responses
Change `agent_executor.invoke()` to `agent_executor.astream_events()` for token streaming.

### Swap LLMs
```python
# Use Anthropic Claude instead of OpenAI
from langchain_anthropic import ChatAnthropic
llm = ChatAnthropic(model="claude-opus-4-20250514")
```

### Add LangSmith tracing
```bash
export LANGCHAIN_TRACING_V2=true
export LANGCHAIN_API_KEY=your-langsmith-key
```
Every agent run will be traced automatically at smith.langchain.com.
