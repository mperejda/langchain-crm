"""
Agent orchestration layer.
Compatible with both legacy and current LangChain agent APIs.
"""
from pathlib import Path
from typing import Any

from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

try:
    from langchain.memory import ConversationBufferMemory
except ModuleNotFoundError:
    from langchain_classic.memory import ConversationBufferMemory

try:
    from langchain.agents import AgentExecutor, create_openai_tools_agent
except ImportError:
    AgentExecutor = None
    create_openai_tools_agent = None
    from langchain.agents import create_agent

from tools.crm_tools import ALL_TOOLS


def _load_system_prompt() -> str:
    path = Path(__file__).parent / "prompts" / "system_prompt.txt"
    return path.read_text(encoding="utf-8").strip()


class CompatibleAgentExecutor:
    """Keep the old `invoke({'input': ...})` interface on newer LangChain."""

    def __init__(self, model: str, verbose: bool = False) -> None:
        self._agent = create_agent(
            model=ChatOpenAI(model=model, temperature=0),
            tools=ALL_TOOLS,
            system_prompt=_load_system_prompt(),
            debug=verbose,
        )
        self._history: list[Any] = []

    def invoke(self, inputs: dict[str, Any]) -> dict[str, str]:
        user_input = inputs["input"]
        result = self._agent.invoke(
            {"messages": [*self._history, HumanMessage(content=user_input)]}
        )

        messages = result.get("messages", [])
        ai_messages = [message for message in messages if isinstance(message, AIMessage)]
        if not ai_messages:
            raise ValueError("Agent returned no assistant message.")

        assistant_message = ai_messages[-1]
        self._history.extend([HumanMessage(content=user_input), assistant_message])
        return {"output": assistant_message.text}


def build_agent(model: str = "gpt-4o", verbose: bool = False) -> Any:
    """Build and return the CRM agent executor."""
    if create_openai_tools_agent and AgentExecutor:
        llm = ChatOpenAI(model=model, temperature=0)
        memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
        )
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", _load_system_prompt()),
                MessagesPlaceholder("chat_history"),
                ("human", "{input}"),
                MessagesPlaceholder("agent_scratchpad"),
            ]
        )
        agent = create_openai_tools_agent(llm=llm, tools=ALL_TOOLS, prompt=prompt)
        return AgentExecutor(
            agent=agent,
            tools=ALL_TOOLS,
            memory=memory,
            verbose=verbose,
            handle_parsing_errors=True,
            max_iterations=6,
        )

    return CompatibleAgentExecutor(model=model, verbose=verbose)
