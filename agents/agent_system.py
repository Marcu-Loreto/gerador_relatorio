#!/usr/bin/env python3
"""
Multi-Agent System for Report Generation
- Reception Agent: Welcomes user cordially
- Report Generator Agent: Creates technical reports using LLM

This module handles only report generation functionality.
"""

import sys
import site
from typing import Any, Dict

from dotenv import load_dotenv

load_dotenv()

# Re-export from submodules for backward compatibility
from agents.config import OPENAI_API_KEY, MODEL_NAME
from agents.cache import AgentCache
from agents.state import AgentState

from agents.reception import (
    get_time_based_greeting,
    get_current_datetime_str,
    extract_name_from_input,
    reception_agent,
)

from agents.router import router_agent

from agents.report_generator import (
    extract_report_info,
    generate_report,
    report_generator_agent,
)


def process_message(user_input: str, current_state: Dict) -> Dict:
    """Main function to process user message through the agent system"""

    selected_model = current_state.get("selected_model", "gpt-4o-mini")

    state: AgentState = {
        "messages": current_state.get("messages", []),
        "user_name": current_state.get("user_name"),
        "conversation_stage": current_state.get("conversation_stage", "greeting"),
        "user_intent": current_state.get("user_intent"),
        "report_data": current_state.get("report_data", {}),
        "report_status": current_state.get("report_status"),
        "report_output": current_state.get("report_output"),
        "selected_model": selected_model,
        "conversation_history": current_state.get("conversation_history", []),
        "error": None,
    }

    stage = state["conversation_stage"]

    # Fluxo de recepção - COM CONTEXTO
    if stage in ["greeting", "collecting_name"]:
        state = reception_agent(user_input, state)

        if state.get("conversation_stage") == "ready":
            state = router_agent(user_input, state)

            if "relatorio" in state.get("user_intent", "") or "relatório" in state.get(
                "user_intent", ""
            ):
                state = report_generator_agent(user_input, state)
                if state.get("report_status") == "generating":
                    state = generate_report(state)

    elif stage == "ready":
        if state.get("user_intent"):
            state = router_agent(user_input, state)
            if "relatorio" in state.get("user_intent", "") or "relatório" in state.get(
                "user_intent", ""
            ):
                state = report_generator_agent(user_input, state)
                if state.get("report_status") == "generating":
                    state = generate_report(state)
        else:
            state = router_agent(user_input, state)

    elif stage == "report_started":
        state = report_generator_agent(user_input, state)

        if state.get("report_status") == "generating":
            state = generate_report(state)
            state["conversation_stage"] = "report_completed"

        elif state.get("report_status") == "collecting":
            state["conversation_stage"] = "report_collecting"

    elif stage == "report_collecting":
        state = extract_report_info(user_input, state)
        report_data = state.get("report_data", {})

        state = report_generator_agent(user_input, state)

        if state.get("report_status") == "generating":
            state = generate_report(state)
            state["conversation_stage"] = "report_completed"

    return {
        "messages": state.get("messages", []),
        "user_name": state.get("user_name"),
        "conversation_stage": state.get("conversation_stage", "greeting"),
        "user_intent": state.get("user_intent"),
        "report_data": state.get("report_data", {}),
        "report_status": state.get("report_status"),
        "report_output": state.get("report_output"),
        "report_output_md": state.get("report_output_md"),
        "report_output_pdf": state.get("report_output_pdf"),
        "selected_model": state.get("selected_model"),
        "conversation_history": state.get("conversation_history", []),
        "error": state.get("error"),
    }

    stage = state["conversation_stage"]

    # Fluxo de recepção - SEMPRE processa primeiro
    if stage in ["greeting", "collecting_name"]:
        state = reception_agent(user_input, state)

        # Se já coletou o nome e está ready, identifica intent
        if state.get("conversation_stage") == "ready":
            state = router_agent(user_input, state)

            # Se intent é relatório, inicia fluxo
            if "relatorio" in state.get("user_intent", "") or "relatório" in state.get(
                "user_intent", ""
            ):
                state = report_generator_agent(user_input, state)
                if state.get("report_status") == "generating":
                    state = generate_report(state)

    elif stage == "ready":
        # Usuário já passou pela recepção, só processa intent
        if state.get("user_intent"):
            state = router_agent(user_input, state)
            if "relatorio" in state.get("user_intent", "") or "relatório" in state.get(
                "user_intent", ""
            ):
                state = report_generator_agent(user_input, state)
                if state.get("report_status") == "generating":
                    state = generate_report(state)
        else:
            state = router_agent(user_input, state)

    elif stage == "report_started":
        state = report_generator_agent(user_input, state)

        if state.get("report_status") == "generating":
            state = generate_report(state)
            state["conversation_stage"] = "report_completed"

        elif state.get("report_status") == "collecting":
            state["conversation_stage"] = "report_collecting"

    elif stage == "report_collecting":
        state = extract_report_info(user_input, state)
        report_data = state.get("report_data", {})

        state = report_generator_agent(user_input, state)

        if state.get("report_status") == "generating":
            state = generate_report(state)
            state["conversation_stage"] = "report_completed"

    return {
        "messages": state.get("messages", []),
        "user_name": state.get("user_name"),
        "conversation_stage": state.get("conversation_stage", "greeting"),
        "user_intent": state.get("user_intent"),
        "report_data": state.get("report_data", {}),
        "report_status": state.get("report_status"),
        "report_output": state.get("report_output"),
        "report_output_md": state.get("report_output_md"),
        "report_output_pdf": state.get("report_output_pdf"),
        "selected_model": state.get("selected_model"),
        "error": state.get("error"),
    }
