"""
LangChain Agentic CRM Assistant
A conversational CRM with memory, tools, and RAG — built with LangChain.
Equivalent to the Semantic Kernel version at github.com/mperejda/agentic-crm-sk
"""
import os
import sys
from agent import build_agent

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌  Set your OPENAI_API_KEY environment variable first.")
        print("    export OPENAI_API_KEY=your-key-here")
        sys.exit(1)

    print("=" * 55)
    print("  🤖  LangChain Agentic CRM Assistant")
    print("=" * 55)
    print("  Try asking:")
    print("    • Add Sarah Connor as a lead")
    print("    • What is our follow-up policy?")
    print("    • Search for Sarah and update her notes")
    print("    • List all contacts")
    print("    • Show me high-priority leads")
    print("  Type 'quit' to exit\n")

    agent_executor = build_agent()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        try:
            response = agent_executor.invoke({"input": user_input})
            print(f"\nAssistant: {response['output']}\n")
        except Exception as e:
            print(f"\n⚠️  Error: {e}\n")

if __name__ == "__main__":
    main()
