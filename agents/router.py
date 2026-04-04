#!/usr/bin/env python3
"""Router agent module"""

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate

from agents.cache import AgentCache
from agents.state import AgentState
from prompts.loader import get_prompt_loader


def get_conversation_context(state: AgentState) -> str:
    """Build context string from conversation history for context awareness"""
    history = state.get("conversation_history", [])
    if not history:
        return ""

    context_parts = []
    for item in history[-3:]:
        context_parts.append(f"Usuário: {item.get('user', '')}")
        context_parts.append(f"Assistente: {item.get('assistant', '')}")

    return "\n".join(context_parts)


def router_agent(user_input: str, state: AgentState) -> AgentState:
    """Router agent - determines user intent with context awareness"""
    selected_model = state.get("selected_model")
    llm = AgentCache.get_llm(model=selected_model, temperature=0.1)
    loader = get_prompt_loader()
    prompt_text = loader.get_router()

    conversation_context = get_conversation_context(state)
    user_name = state.get("user_name", "")

    context_info = (
        f"\n\nContexto recente:\n{conversation_context}" if conversation_context else ""
    )
    name_info = f"\nO usuário se chama: {user_name}" if user_name else ""

    full_prompt = f"""{prompt_text}{context_info}{name_info}

Analise a intenção do usuário atual: "{user_input}"
Responda apenas com a intenção (ex: relatório, ajuda, outra)."""

    prompt = ChatPromptTemplate.from_messages(
        [SystemMessage(content=full_prompt), HumanMessage(content=user_input)]
    )
    chain = prompt | llm

    resp = chain.invoke({})
    intent = resp.content.strip().lower()
    state["user_intent"] = intent

    if "relatorio" in intent or "relatório" in intent:
        msg = AIMessage(
            content="📊 Perfeito! Vou te ajudar a criar um relatório técnico.\n\nMe conta, sobre o que você precisa do relatório?",
            additional_kwargs={"agent_name": "router"},
        )
    else:
        name_ref = f", {user_name}" if user_name else ""
        msg = AIMessage(
            content=f"Posso te ajudar com relatórios técnicos{name_ref}. O que você precisa?",
            additional_kwargs={"agent_name": "router"},
        )

    state["messages"].append(msg)
    return state
