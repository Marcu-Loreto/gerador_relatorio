#!/usr/bin/env python3
"""Reception agent module"""

from datetime import datetime, timezone, timedelta
from typing import Optional

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from agents.cache import AgentCache
from agents.state import AgentState
from prompts.loader import get_prompt_loader


def get_time_based_greeting() -> str:
    """Get greeting based on current time (America/Sao_Paulo timezone)"""
    tz = timezone(timedelta(hours=-3))
    hour = datetime.now(tz).hour

    if 5 <= hour < 12:
        return "Bom dia"
    elif 12 <= hour < 18:
        return "Boa tarde"
    return "Boa noite"


def get_current_datetime_str() -> str:
    """Get current datetime string for Sao Paulo timezone"""
    tz = timezone(timedelta(hours=-3))
    return datetime.now(tz).strftime("%d/%m/%Y %H:%M")


def extract_name_from_input(text: str) -> Optional[str]:
    """Extract name from user input"""
    words = text.split()
    for i, w in enumerate(words):
        w_lower = w.lower().strip(".,!?")
        if w_lower in ["meu", "sou", "chamo", "nome"]:
            if i + 1 < len(words):
                next_word = words[i + 1].strip(".,!?")
                if len(next_word) > 1 and next_word.lower() not in ["não", "tenho"]:
                    return next_word
    return None


def reception_agent(user_input: str, state: AgentState) -> AgentState:
    """Reception agent - welcomes user and collects name"""
    selected_model = state.get("selected_model")
    llm = AgentCache.get_llm(model=selected_model, temperature=0.7)
    messages = state.get("messages", [])
    loader = get_prompt_loader()
    prompt_text = loader.get_reception()

    if state.get("conversation_stage") == "greeting":
        greeting = get_time_based_greeting()
        now_str = get_current_datetime_str()

        welcome = AIMessage(
            content=f"""{greeting}! 👋

Bem-vindo ao Sistema de Relatórios Inteligentes!

Horário atual: {now_str}

Sou o agente de recepção. Como posso chamá-lo?

Meu serviço:
- 📊 **Geração de relatórios técnicos** - Crie relatórios profissionais em .md, .docx e .pdf""",
            additional_kwargs={"agent_name": "reception"},
        )
        state["messages"] = messages + [welcome]
        state["conversation_stage"] = "collecting_name"

    elif state.get("conversation_stage") == "collecting_name":
        name = extract_name_from_input(user_input)
        if name:
            state["user_name"] = name

        user_msg = HumanMessage(content=user_input)
        all_msgs = messages + [user_msg]

        prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(content=prompt_text),
                MessagesPlaceholder(variable_name="messages"),
            ]
        )
        chain = prompt | llm

        response = chain.invoke({"messages": all_msgs})
        response.response_metadata = {"agent_name": "reception"}
        response = AIMessage(
            content=response.content,
            additional_kwargs={"agent_name": "reception"},
        )
        state["messages"].append(response)
        state["conversation_stage"] = "ready"

    return state
