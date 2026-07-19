from langchain_groq import ChatGroq
from state import State
from retriever import academic_retriever, fee_retriever

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.4)

def classifier_node(state: State):
    last_message = state['messages'][-1].content
    prompt = f"Classify into 'academic', 'fee', or 'general'. Query: {last_message}. Return only one word."
    category = llm.invoke(prompt).content.strip().lower()
    return {"query_type": "academic" if "academic" in category else "fee" if "fee" in category else "general"}

def academic_rag_node(state: State):
    docs = academic_retriever.invoke(state["messages"][-1].content)
    return {"retrieved_context": "\n\n".join([d.page_content for d in docs])}

def fee_rag_node(state: State):
    docs = fee_retriever.invoke(state["messages"][-1].content)
    return {"retrieved_context": "\n\n".join([d.page_content for d in docs])}

def general_node(state: State):
    return {"retrieved_context": "NO_RETRIEVAL_NEEDED"}

def response_node(state: State):
    query = state["messages"][-1].content
    prog = state.get("programme", "Unknown")
    context = state["retrieved_context"]
    prompt = f"Assistant for {prog} student. Context: {context}. Query: {query}. Provide friendly answer."
    response = llm.invoke(prompt)
    return {"messages": [("ai", response.content.strip())]}