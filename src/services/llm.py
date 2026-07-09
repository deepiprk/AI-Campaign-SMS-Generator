from langchain_ollama import ChatOllama

def get_llm():
    """
    Returns the Ollama LLM instance.
    """

    llm = ChatOllama(
        model="qwen2.5:3b",
        temperature=0.7,
    )

    return llm