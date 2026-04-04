#!/usr/bin/env python3
"""Cache management for the multi-agent system"""

import os
from typing import Optional

from langchain_openai import ChatOpenAI

from agents.config import MODEL_NAME, OPENAI_API_KEY, TEMPERATURE


class AgentCache:
    """Cache for expensive operations (LLM, whisper model)"""

    _llm_instance: Optional[ChatOpenAI] = None
    _whisper_model = None

    @classmethod
    def get_llm(cls, model: str = None, temperature: float = TEMPERATURE) -> ChatOpenAI:
        model = model or MODEL_NAME

        api_key = OPENAI_API_KEY if OPENAI_API_KEY else None

        if not api_key or not isinstance(api_key, str) or len(api_key.strip()) == 0:
            raise ValueError(
                "OPENAI_API_KEY não configurada ou inválida. "
                "Configure a variável de ambiente OPENAI_API_KEY com uma chave válida."
            )

        api_key = api_key.strip()

        if cls._llm_instance is None or cls._llm_instance.model != model:
            cls._llm_instance = ChatOpenAI(
                model=model,
                api_key=api_key,
                temperature=temperature,
            )

        return cls._llm_instance

    @classmethod
    def get_whisper_model(cls):
        if cls._whisper_model is None:
            from faster_whisper import WhisperModel
            from agents.config import (
                WHISPER_MODEL_SIZE,
                WHISPER_DEVICE,
                WHISPER_COMPUTE_TYPE,
            )

            cls._whisper_model = WhisperModel(
                WHISPER_MODEL_SIZE,
                device=WHISPER_DEVICE,
                compute_type=WHISPER_COMPUTE_TYPE,
            )
        return cls._whisper_model

    @classmethod
    def clear(cls):
        cls._llm_instance = None
        cls._whisper_model = None
