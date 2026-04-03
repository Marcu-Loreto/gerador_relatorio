#!/usr/bin/env python3
"""Router agent module"""

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate

from agents.cache import AgentCache
from agents.state import AgentState
from prompts.loader import get_prompt_loader


def router_agent(user_input: str, state: AgentState) -> AgentState:
    """Router agent - determines user intent"""
    selected_model = state.get("selected_model")
    llm = AgentCache.get_llm(model=selected_model, temperature=0.1)
    loader = get_prompt_loader()
    prompt_text = loader.get_router()

    prompt = ChatPromptTemplate.from_messages(
        [SystemMessage(content=prompt_text), HumanMessage(content=user_input)]
    )
    chain = prompt | llm

    resp = chain.invoke({})
    intent = resp.content.strip().lower()
    state["user_intent"] = intent

    if "relatorio" in intent or "relatório" in intent:
        msg = AIMessage(
            content="📊 Vou direcioná-lo ao agente de relatórios técnicos.\n\nPor favor, aguarde...",
            additional_kwargs={"agent_name": "router"},
        )
    else:
        msg = AIMessage(
            content="Posso ajudá-lo a gerar relatórios técnicos profissionais. Como você gostaria de prosseguir?",
            additional_kwargs={"agent_name": "router"},
        )

    state["messages"].append(msg)
    return state
