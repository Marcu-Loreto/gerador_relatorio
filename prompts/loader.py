#!/usr/bin/env python3
"""
Prompt Loader - Carrega prompts dos arquivos .md
With caching to avoid repeated disk reads
"""

from functools import lru_cache
from pathlib import Path
from typing import Optional


class PromptLoader:
    """Carrega prompts de arquivos .md"""

    def __init__(self, prompts_dir: str = None):
        if prompts_dir is None:
            base_dir = Path(__file__).parent.parent
            self.prompts_dir = base_dir / "prompts"
        else:
            self.prompts_dir = Path(prompts_dir)

    @lru_cache(maxsize=8)
    def load(self, agent_name: str) -> str:
        """Carrega prompt de um agente específico (cached)"""
        prompt_file = self.prompts_dir / f"{agent_name}.md"

        if not prompt_file.exists():
            raise FileNotFoundError(f"Prompt não encontrado: {prompt_file}")

        return prompt_file.read_text(encoding="utf-8")

    def get_reception(self) -> str:
        return self.load("recepcao")

    def get_router(self) -> str:
        return self.load("roteador")

    def get_video_extractor(self) -> str:
        return self.load("video_extractor")

    def get_report_generator(self) -> str:
        return self.load("report_generator")

    def get_rag_video(self) -> str:
        return self.load("video_extractor")

    def get_rag_report(self) -> str:
        return self.load("report_generator")


_prompt_loader: Optional[PromptLoader] = None


def get_prompt_loader() -> PromptLoader:
    """Obtém instância global do loader"""
    global _prompt_loader
    if _prompt_loader is None:
        _prompt_loader = PromptLoader()
    return _prompt_loader


def clear_prompt_cache():
    """Limpa o cache de prompts"""
    loader = get_prompt_loader()
    loader.load.cache_clear()


if __name__ == "__main__":
    loader = get_prompt_loader()
    print("Recepção:", loader.get_reception()[:100], "...")
    print("Roteador:", loader.get_router()[:100], "...")
    print("Vídeo:", loader.get_video_extractor()[:100], "...")
    print("Relatório:", loader.get_report_generator()[:100], "...")
