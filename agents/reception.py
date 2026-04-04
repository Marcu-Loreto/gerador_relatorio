#!/usr/bin/env python3
"""Reception agent module"""

from datetime import datetime, timezone, timedelta
from typing import Optional, List, Dict, Any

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
    text_lower = text.lower()

    name_patterns = [
        "me chamo ",
        "chamo ",
        "meu nome é ",
        "sou o ",
        "sou a ",
        "meu nome ",
        "nome ",
        "tem ",
    ]

    for pattern in name_patterns:
        if pattern in text_lower:
            idx = text_lower.find(pattern) + len(pattern)
            remaining = text[idx:].strip()
            words = remaining.split()
            if words:
                name = words[0].strip(".,!?")
                if len(name) > 1 and name.lower() not in ["não", "tenho", "um", "uma"]:
                    return name.capitalize()

    import re

    match = re.search(r"sou\s+(?:o\s+|a\s+)?(\w+)", text_lower)
    if match:
        name = match.group(1)
        if len(name) > 1:
            return name.capitalize()

    return None


def get_user_name(state: AgentState) -> str:
    """Get user name from state or empty string"""
    return state.get("user_name", "")


def get_conversation_context(state: AgentState) -> str:
    """Build context string from conversation history for humanization"""
    history = state.get("conversation_history", [])
    if not history:
        return ""

    context_parts = []
    for item in history[-5:]:
        context_parts.append(f"Usuário: {item.get('user', '')}")
        context_parts.append(f"Assistente: {item.get('assistant', '')}")

    return "\n".join(context_parts)


def reception_agent(user_input: str, state: AgentState) -> AgentState:
    """Reception agent - welcomes user and collects name with context awareness"""
    selected_model = state.get("selected_model")
    llm = AgentCache.get_llm(model=selected_model, temperature=0.7)
    messages = state.get("messages", [])
    loader = get_prompt_loader()
    prompt_text = loader.get_reception()

    conversation_context = get_conversation_context(state)

    if state.get("conversation_stage") == "greeting":
        greeting = get_time_based_greeting()
        user_name = get_user_name(state)

        if user_name:
            welcome = AIMessage(
                content=f"{greeting}! 👋\n\nQue bom ter você de volta, {user_name}! Como posso ajudar?",
                additional_kwargs={"agent_name": "reception"},
            )
        else:
            welcome = AIMessage(
                content=f"{greeting}! 👋\n\nSou o assistente de relatórios técnicos. Como posso te ajudar?",
                additional_kwargs={"agent_name": "reception"},
            )
        state["messages"] = messages + [welcome]
        state["conversation_stage"] = "collecting_name"

    elif state.get("conversation_stage") == "collecting_name":
        name = extract_name_from_input(user_input)
        if name:
            state["user_name"] = name

        user_name = state.get("user_name", "")

        context_info = (
            f"\n\nContexto da conversa anterior:\n{conversation_context}"
            if conversation_context
            else ""
        )

        system_prompt = f"""{prompt_text}

O usuário está interagindo com você agora.{" Você sabe que o usuário se chama " + user_name if user_name else ""}{context_info}

Responda de forma natural, breve (máx 2 linhas), e use o nome do usuário se souber.
NUNCA repita a pergunta do usuário."""

        system_msg = SystemMessage(content=system_prompt)

        user_msg = HumanMessage(content=user_input)

        previous_msgs = messages[-8:] if len(messages) > 8 else messages

        prompt = ChatPromptTemplate.from_messages(
            [system_msg, MessagesPlaceholder(variable_name="history"), user_msg]
        )
        chain = prompt | llm

        response = chain.invoke({"history": previous_msgs, "user_name": user_name})

        response = AIMessage(
            content=response.content,
            additional_kwargs={"agent_name": "reception"},
        )
        state["messages"].append(response)
        state["conversation_stage"] = "ready"

    return state
