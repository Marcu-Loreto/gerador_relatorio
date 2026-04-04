#!/usr/bin/env python3
"""State definitions for the multi-agent system"""

from typing import TypedDict, Optional, Dict, List, Any
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    """State for the LangGraph agent system"""

    messages: List[BaseMessage]
    user_name: Optional[str]
    conversation_stage: str
    user_intent: Optional[str]
    video_path: Optional[str]
    video_format: Optional[str]
    video_status: Optional[str]
    video_output: Optional[str]
    report_data: Dict[str, str]
    report_status: Optional[str]
    report_output: Optional[str]
    selected_model: Optional[str]
    conversation_history: List[Dict[str, Any]]
    error: Optional[str]
