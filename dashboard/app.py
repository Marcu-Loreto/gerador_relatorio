#!/usr/bin/env python3
"""
Dashboard UI for the Multi-Agent System
Uses Streamlit for the user interface
Optimized with caching and state management
"""

import streamlit as st
import os
import sys
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any
import site

# Add user site-packages to path for langgraph and other libs
user_site = site.getusersitepackages()
if user_site not in sys.path:
    sys.path.insert(0, user_site)

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load environment variables
from dotenv import load_dotenv

load_dotenv()

# ============= CONFIG =============
st.set_page_config(
    page_title="Sistema de Agentes Inteligentes",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============= LOCALSTORAGE FOR PERSISTENCE =============
def load_from_localstorage():
    """Load conversation state from browser localStorage"""
    st.markdown(
        """
    <script>
    function loadState() {
        const saved = localStorage.getItem('agent_conversation_state');
        if (saved) {
            try {
                window.parent.postMessage({type: 'streamlit:setComponentValue', value: saved}, '*');
            } catch(e) {}
        }
    }
    window.addEventListener('load', loadState);
    </script>
    """,
        unsafe_allow_html=True,
    )


def save_to_localstorage(state_dict):
    """Save conversation state to browser localStorage"""
    import json

    state_json = json.dumps(state_dict, default=str)
    st.markdown(
        f"""
        <script>
        localStorage.setItem('agent_conversation_state', `{state_json}`);
        </script>
        """,
        unsafe_allow_html=True,
    )


def load_from_localstorage_js():
    """JavaScript to load state from localStorage"""
    return """
    <script>
    function getLocalStorageState() {
        var saved = localStorage.getItem('agent_conversation_state');
        if (saved) {
            try {
                window.parent.postMessage({type: 'streamlit:setComponentValue', value: saved}, '*');
            } catch(e) {}
        }
    }
    getLocalStorageState();
    </script>
    """


def clear_localstorage():
    """Clear localStorage"""
    st.markdown(
        """
        <script>
        localStorage.removeItem('agent_conversation_state');
        </script>
        """,
        unsafe_allow_html=True,
    )


# ============= SESSION STATE INIT =============
def initialize_session():
    """Initialize session state with LocalStorage persistence"""
    if "initialized" not in st.session_state:
        st.session_state.initialized = True
        st.session_state.report_processing_started = False
        st.session_state.messages = []
        st.session_state.user_name = None
        st.session_state.conversation_stage = "greeting"
        st.session_state.user_intent = None
        st.session_state.report_data = {
            "status": None,
            "output": None,
            "output_md": None,
            "output_pdf": None,
        }
        st.session_state.uploaded_files = []
        st.session_state.processed_doc_files = []
        st.session_state.show_report_content = False
        st.session_state.report_history = []
        st.session_state.current_step = "inicio"
        st.session_state.generation_progress = 0
        st.session_state.is_generating = False
        st.session_state.conversation_history = []

        # Try to restore from localStorage
        try:
            import json

            st.markdown(
                """
            <script>
            var saved = localStorage.getItem('agent_conversation_state');
            if (saved) {
                try {
                    var data = JSON.parse(saved);
                    window.parent.postMessage({type: 'streamlit:setComponentValue', value: saved}, '*');
                } catch(e) {}
            }
            </script>
            """,
                unsafe_allow_html=True,
            )
        except:
            pass
        st.session_state.is_generating = False
        st.session_state.conversation_history = []


def restore_from_localstorage():
    """Show button to restore conversation from localStorage"""
    st.markdown(
        """
    <script>
    function checkLocalStorage() {
        var saved = localStorage.getItem('agent_conversation_state');
        if (saved) {
            try {
                var data = JSON.parse(saved);
                if (data.messages && data.messages.length > 0) {
                    document.getElementById('restoreBtn')?.style?.display = 'block';
                }
            } catch(e) {}
        }
    }
    setTimeout(checkLocalStorage, 1000);
    </script>
    <button id="restoreBtn" style="display:none; background:#4CAF50; color:white; padding:10px 20px; border:none; border-radius:5px; cursor:pointer; margin:10px 0;">
        🔄 Restaurar conversa anterior
    </button>
    """,
        unsafe_allow_html=True,
    )


initialize_session()


# ============= LOCALSTORAGE AUTO-RESTORE =============
def setup_localstorage_restore():
    """Setup auto-restore from localStorage on page load"""
    st.markdown(
        """
    <script>
    (function() {
        setTimeout(function() {
            var saved = localStorage.getItem('agent_conversation_state');
            if (saved && saved.length > 10) {
                try {
                    var data = JSON.parse(saved);
                    if (data.conversation_stage && data.conversation_stage !== 'greeting') {
                        var container = document.querySelector('.main') || document.body;
                        var btn = document.createElement('button');
                        btn.id = 'restore_btn';
                        btn.innerHTML = '🔄 Continuar conversa anterior';
                        btn.style.cssText = 'background:#2196F3; color:white; padding:12px 24px; border:none; border-radius:8px; cursor:pointer; margin:15px; font-size:14px;';
                        btn.onclick = function() {
                            window.location.href = window.location.href + (window.location.href.includes('?') ? '&' : '?') + 'restore=true';
                        };
                        var existing = document.getElementById('restore_btn');
                        if (!existing && data.messages && data.messages.length > 0) {
                            var mainContent = document.querySelector('.stApp');
                            if (mainContent) {
                                var div = document.createElement('div');
                                div.style.cssText = 'padding:10px; margin-bottom:10px;';
                                div.appendChild(btn);
                                mainContent.insertBefore(div, mainContent.firstChild);
                            }
                        }
                    }
                } catch(e) {
                    console.log('LocalStorage restore error:', e);
                }
            }
        }, 800);
    })();
    </script>
    """,
        unsafe_allow_html=True,
    )


setup_localstorage_restore()


# ============= CUSTOM CSS =============
st.markdown(
    """
<style>
    .main-header {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
        padding: 1rem 0;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .agent-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .success-box {
        background-color: #e8f5e9;
        border: 1px solid #4caf50;
        border-radius: 0.5rem;
        padding: 1rem;
    }
    .error-box {
        background-color: #ffebee;
        border: 1px solid #f44336;
        border-radius: 0.5rem;
        padding: 1rem;
    }
    .info-box {
        background-color: #e1f5fe;
        border: 1px solid #03a9f4;
        border-radius: 0.5rem;
        padding: 1rem;
    }
    .stButton > button {
        width: 100%;
    }
    div[data-testid="stFileUploader"] {
        padding: 1rem;
    }
    .step-indicator {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem;
        background: #f5f5f5;
        border-radius: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .step-active {
        background: #e3f2fd;
        border: 1px solid #2196f3;
    }
</style>
""",
    unsafe_allow_html=True,
)


# ============= CACHED FUNCTIONS =============
@st.cache_data(show_spinner=False)
def save_uploaded_file(uploaded_file) -> str:
    """Save uploaded file (cached to avoid re-saving)"""
    save_dir = Path("uploads")
    save_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # Use a hash to avoid duplicate saves
    file_hash = hashlib.md5(uploaded_file.getvalue()).hexdigest()[:8]
    filename = f"{file_hash}_{uploaded_file.name}"
    file_path = save_dir / filename

    if not file_path.exists():
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

    return str(file_path)


def get_last_ai_message(messages) -> str:
    """Helper to get last AI response from messages"""
    for msg in reversed(messages):
        # Handle langchain messages
        if hasattr(msg, "type") and msg.type == "ai":
            return msg.content
        # Handle any object with content
        if hasattr(msg, "content"):
            return msg.content
    return ""


# ============= AGENT PROCESSING =============
def process_agent_message(user_input: str) -> str:
    """Process message through agent system (with context from history)"""
    from agents.agent_system import process_message

    # Build current state from session WITH context
    current_state = {
        "messages": [],
        "user_name": st.session_state.user_name,
        "conversation_stage": st.session_state.conversation_stage,
        "user_intent": st.session_state.user_intent,
        "report_data": st.session_state.report_data.copy(),
        "report_status": st.session_state.report_data.get("status"),
        "report_output": st.session_state.report_data.get("output"),
        "report_output_md": st.session_state.report_data.get("output_md"),
        "report_output_pdf": st.session_state.report_data.get("output_pdf"),
        "selected_model": st.session_state.get("selected_model", "gpt-4o-mini"),
        "conversation_history": st.session_state.get("conversation_history", []),
        "error": None,
    }

    # Add messages to state (full context for humanization)
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            from langchain_core.messages import HumanMessage

            current_state["messages"].append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            from langchain_core.messages import AIMessage

            current_state["messages"].append(AIMessage(content=msg["content"]))

    # Process through agent
    result = process_message(user_input, current_state)

    messages = result.get("messages", [])

    # Extrair response e agente da última mensagem
    response = ""
    last_agent = "Agente"
    last_agent_color = "#9c27b0"

    if messages:
        last_msg = messages[-1]
        response = last_msg.content if hasattr(last_msg, "content") else str(last_msg)

        if hasattr(last_msg, "additional_kwargs"):
            agent_info = last_msg.additional_kwargs.get("agent_name")
            if agent_info:
                last_agent = agent_info

    # Atualizar sessão com as mensagens e agente
    for msg in messages:
        if hasattr(msg, "content"):
            content = msg.content
            # Verificar identificação do agente
            agent_name = "Agente"
            agent_color = "#9c27b0"
            if hasattr(msg, "additional_kwargs"):
                agent_info = msg.additional_kwargs.get("agent_name")
                if agent_info == "reception":
                    agent_name = "Reception"
                    agent_color = "#2196F3"
                elif agent_info == "router":
                    agent_name = "Router"
                    agent_color = "#FF9800"
                elif agent_info == "report_generator":
                    agent_name = "Report Generator"
                    agent_color = "#4CAF50"

            # Não duplicar mensagens já adicionadas
            msg_exists = any(
                m.get("role") == "assistant" and m.get("content") == content
                for m in st.session_state.messages
            )
            if not msg_exists:
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": content,
                        "agent": agent_name,
                        "agent_color": agent_color,
                        "timestamp": datetime.now().isoformat(),
                    }
                )

    # Update session state from result (result IS the state directly)
    new_state = result

    st.session_state.user_name = new_state.get("user_name", st.session_state.user_name)
    st.session_state.conversation_stage = new_state.get(
        "conversation_stage", st.session_state.conversation_stage
    )
    st.session_state.user_intent = new_state.get(
        "user_intent", st.session_state.user_intent
    )

    # Update conversation history for context
    history = st.session_state.get("conversation_history", [])
    history.append(
        {
            "user": user_input,
            "assistant": response,
            "stage": st.session_state.conversation_stage,
            "timestamp": datetime.now().isoformat(),
        }
    )
    st.session_state.conversation_history = history[-20:]  # Keep last 20 exchanges

    # Save to localStorage for persistence
    save_to_localstorage(
        {
            "messages": st.session_state.messages,
            "user_name": st.session_state.user_name,
            "conversation_stage": st.session_state.conversation_stage,
            "user_intent": st.session_state.user_intent,
            "conversation_history": st.session_state.conversation_history,
            "report_data": st.session_state.report_data,
        }
    )

    # Update report data
    if new_state.get("report_data"):
        st.session_state.report_data.update(new_state["report_data"])
    if new_state.get("report_status"):
        st.session_state.report_data["status"] = new_state["report_status"]
    if new_state.get("report_output"):
        st.session_state.report_data["output"] = new_state["report_output"]
    if new_state.get("report_output_md"):
        st.session_state.report_data["output_md"] = new_state["report_output_md"]
    if new_state.get("report_output_pdf"):
        st.session_state.report_data["output_pdf"] = new_state["report_output_pdf"]

    return response


# ============= UI COMPONENTS =============
def render_progress_indicator():
    """Render progress indicator during report generation"""
    stage = st.session_state.get("conversation_stage", "")
    is_generating = st.session_state.get("is_generating", False)

    if is_generating or stage in [
        "report_started",
        "report_collecting",
        "report_generating",
    ]:
        with st.expander("⚙️ Progresso", expanded=True):
            steps = [
                ("inicio", "👋 Início"),
                ("upload", "📤 Carregando"),
                ("analise", "🔍 Analisando"),
                ("perguntas", "❓ Coleta Info"),
                ("gerando", "⚙️ Gerando"),
                ("concluido", "✅ Concluído"),
            ]

            current_idx = 0
            stage_map = {
                "greeting": 0,
                "ready": 1,
                "report_started": 2,
                "report_collecting": 3,
                "report_generating": 4,
                "report_completed": 5,
            }
            current_idx = stage_map.get(stage, 0)

            # Progress bar
            progress = (current_idx + 1) / len(steps)
            st.progress(progress)

            # Step indicators
            for i, (step_id, step_name) in enumerate(steps):
                if i == current_idx:
                    st.markdown(f"**→ {step_name}**")
                elif i < current_idx:
                    st.markdown(f"✅ {step_name}")
                else:
                    st.markdown(f"⬜ {step_name}")


def render_report_history():
    """Render report history panel in sidebar"""
    from pathlib import Path

    reports_dir = Path("relatorios")
    if not reports_dir.exists():
        return

    # Get all report files
    reports = []
    for f in reports_dir.glob("relatorio_tecnico_*.docx"):
        name = f.name
        size = f.stat().st_size / 1024
        date = f.stat().st_mtime
        reports.append(
            {
                "name": name,
                "path": str(f),
                "size": size,
                "date": date,
                "md": str(f.with_suffix(".md")),
                "pdf": str(f.with_suffix(".pdf")),
            }
        )

    # Sort by date (newest first)
    reports.sort(key=lambda x: x["date"], reverse=True)

    if reports:
        with st.expander("📚 Histórico de Relatórios", expanded=False):
            st.write(f"**Total: {len(reports)} relatórios**")

            for i, report in enumerate(reports[:10]):
                from datetime import datetime

                date_str = datetime.fromtimestamp(report["date"]).strftime(
                    "%d/%m %H:%M"
                )

                with st.container():
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"**{report['name'][:25]}...**")
                        st.caption(f"{date_str} • {report['size']:.0f}KB")
                    with col2:
                        if st.button("📂", key=f"open_{i}"):
                            # Carregar relatório no estado
                            st.session_state.report_data["output"] = report["path"]
                            st.session_state.report_data["output_md"] = (
                                report["md"] if Path(report["md"]).exists() else None
                            )
                            st.session_state.report_data["output_pdf"] = (
                                report["pdf"] if Path(report["pdf"]).exists() else None
                            )
                            st.session_state.report_data["status"] = "completed"
                            st.session_state.show_report_content = True
                            st.rerun()

                    if i < len(reports) - 1:
                        st.divider()


def render_sidebar():
    """Render sidebar with upload options - Report Generation only"""
    with st.sidebar:
        st.title("⚙️ Configurações")

        available_models = [
            "gpt-4o-mini",
            "gpt-4o",
            "gpt-4-turbo",
            "gpt-3.5-turbo",
        ]
        selected_model = st.selectbox(
            "Modelo do Agente",
            available_models,
            index=0,
            help="Selecione o modelo GPT para geração de relatórios",
            key="model_selector",
        )
        if "selected_model" not in st.session_state:
            st.session_state.selected_model = "gpt-4o-mini"
        if selected_model != st.session_state.selected_model:
            st.session_state.selected_model = selected_model

        st.divider()

        # Agentes do sistema
        st.markdown("### 🤖 Agentes do Sistema")

        st.markdown(
            """
        <style>
            .agent-reception { color: #2196F3; font-weight: bold; }
            .agent-router { color: #FF9800; font-weight: bold; }
            .agent-report { color: #4CAF50; font-weight: bold; }
        </style>
        <p><span class="agent-reception">👤 Recepção</span> - Boas-vindas e identificação</p>
        <p><span class="agent-router">🔀 Direcionador</span> - Direcionamento</p>
        <p><span class="agent-report">📊 Agente de Relatórios</span> - Geração de relatórios</p>
        """,
            unsafe_allow_html=True,
        )

        st.divider()
        st.title("📁 Upload de Documentos")

        st.markdown("### 📄 Documentos para Relatório")

        doc_file = st.file_uploader(
            "Selecione um documento (PDF, DOCX, TXT, etc)",
            type=["pdf", "docx", "txt", "md", "json", "csv", "xlsx", "xls"],
            help="Documentos para gerar relatório técnico",
            key="doc_file_uploader",
        )

        if "processed_doc_files" not in st.session_state:
            st.session_state.processed_doc_files = []

        if doc_file:
            already_processed = doc_file.name in st.session_state.get(
                "processed_doc_files", []
            )

            if not already_processed:
                saved_path = save_uploaded_file(doc_file)
                st.session_state.uploaded_files.append(
                    {"name": doc_file.name, "path": saved_path, "type": doc_file.type}
                )
                st.session_state.report_data["test_file"] = saved_path
                st.session_state.processed_doc_files.append(doc_file.name)
                st.success(f"✅ Documento carregado: {doc_file.name}")

                if not st.session_state.get("report_processing_started"):
                    st.session_state.report_processing_started = True
                    st.session_state.conversation_stage = "report_started"
                    st.session_state.user_intent = "relatorio"
                    st.session_state.report_status = "collecting"

                    user_msg = f"Quero gerar um relatório técnico com o documento {doc_file.name}"
                    st.session_state.messages.append(
                        {
                            "role": "user",
                            "content": user_msg,
                            "timestamp": datetime.now().isoformat(),
                        }
                    )

                    with st.spinner("Analisando documento e coletando informações..."):
                        response = process_agent_message(user_msg)

                    # As mensagens já são adicionadas pelo process_agent_message
                    # Não precisa adicionar manualmente

                    st.toast(
                        "📋 Documento analisado! Responda às perguntas.", icon="✅"
                    )

                    st.rerun()

        # Show session state status
        with st.expander("💾 Status"):
            st.write(f"Mensagens: {len(st.session_state.messages)}")
            st.write(f"Arquivos: {len(st.session_state.uploaded_files)}")


def render_chat():
    """Render chat interface"""
    st.title("📊 Sistema de Relatórios Inteligentes")
    st.markdown("*v1.0 | Criado por Marcu Loreto*")

    # Botão para resetar conversa
    col1, col2 = st.columns([6, 1])
    with col1:
        pass
    with col2:
        if st.button("🔄 Novo", help="Iniciar nova conversa"):
            st.session_state.messages = []
            st.session_state.conversation_stage = "greeting"
            st.session_state.user_intent = None
            st.session_state.user_name = None
            st.session_state.report_data = {
                "status": None,
                "output": None,
                "output_md": None,
                "output_pdf": None,
            }
            st.session_state.uploaded_files = []
            st.session_state.processed_doc_files = []
            st.session_state.report_processing_started = False
            st.session_state.conversation_history = []
            clear_localstorage()
            st.rerun()

    # Welcome message
    if not st.session_state.messages:
        st.markdown(
            """
        <div class="info-box">
            <h3>👋 Bem-vindo!</h3>
            <p>Sou o agente de geração de relatórios técnicos. Como posso ajudá-lo hoje?</p>
            <p><strong>Serviços disponíveis:</strong></p>
            <ul>
                <li>📊 <strong>Relatórios técnicos</strong> - Crie relatórios profissionais a partir de documentos</li>
            </ul>
        </div>
        """,
            unsafe_allow_html=True,
        )
        st.markdown("---")

    # Display messages (filter out echo/repeated messages)
    for msg in st.session_state.messages:
        # Skip messages that are echoes of user input
        content = msg.get("content", "")
        role = msg.get("role", "")

        # Skip if message appears to be echoing the user
        skip_patterns = [
            "você disse",
            "you said",
            "então você",
            "como mencionado",
            "como dito",
            "conforme dito",
            "entendi que você",
            "percebi que você",
        ]

        should_skip = False
        if role == "assistant":
            content_lower = content.lower()
            for pattern in skip_patterns:
                if pattern in content_lower:
                    should_skip = True
                    break

        if should_skip:
            continue

        if role == "user":
            with st.chat_message("user", avatar="👤"):
                st.markdown(msg["content"])
        else:
            # Identificar agente pela mensagem ou stage
            agent_key = msg.get("agent", "Agente").lower()

            # Mapeamento para nomes em português
            agent_names = {
                "reception": ("Recepção", "#2196F3"),
                "router": ("Direcionador", "#FF9800"),
                "report generator": ("Agente de Relatórios", "#4CAF50"),
            }

            # Se agente não é um dos conhecidos, pular (não mostrar)
            if agent_key not in agent_names:
                continue

            agent_name, agent_color = agent_names.get(agent_key, ("Agente", "#9c27b0"))

            agent_badge = f'<span style="background-color:{agent_color};color:white;padding:2px 8px;border-radius:10px;font-size:12px;">{agent_name}</span>'

            with st.chat_message("assistant", avatar="🤖"):
                st.markdown(
                    f"{agent_badge}<br><br>{msg['content']}", unsafe_allow_html=True
                )

    # Chat input
    if prompt := st.chat_input("Digite sua mensagem..."):
        # Add user message
        st.session_state.messages.append(
            {"role": "user", "content": prompt, "timestamp": datetime.now().isoformat()}
        )

        # Process through agent (with loading state)
        with st.spinner("Processando..."):
            response = process_agent_message(prompt)

        st.rerun()


def render_status_panel():
    """Render status panel showing current processing"""
    with st.expander("📊 Status do Processamento", expanded=False):
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("**👤 Usuário**")
            st.write(st.session_state.get("user_name", "Não identificado"))

        with col2:
            st.markdown("**🎯 Intenção**")
            intent = st.session_state.get("user_intent", "Aguardando...")
            st.write(intent)

        with col3:
            st.markdown("**📍 Etapa**")
            st.code(st.session_state.conversation_stage)

        # Report status
        if st.session_state.report_data.get("status"):
            st.markdown("---")
            st.markdown("**📊 Relatório**")
            st.write(f"Status: {st.session_state.report_data.get('status', 'N/A')}")
            if st.session_state.report_data.get("output"):
                st.write(f"📄 Saída: `{st.session_state.report_data['output']}`")


def render_report_panel():
    """Render panel showing generated report with view, edit and export options"""
    report_output = st.session_state.report_data.get("output")
    report_output_md = st.session_state.report_data.get("output_md")
    report_output_pdf = st.session_state.report_data.get("output_pdf")
    report_status = st.session_state.report_data.get("status")

    if report_status == "completed" and report_output:
        with st.expander("📄 Relatório Gerado", expanded=True):
            # Botões de ação
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                if st.button("👁️ Ver Conteúdo", key="btn_view_report"):
                    st.session_state.show_report_content = not st.session_state.get(
                        "show_report_content", False
                    )

            with col2:
                # Download DOCX
                try:
                    with open(report_output, "rb") as f:
                        st.download_button(
                            "📄 DOCX",
                            f.read(),
                            file_name=report_output.split("/")[-1],
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key="btn_download_docx",
                        )
                except:
                    st.warning("DOCX não encontrado")

            with col3:
                # Download PDF
                if report_output_pdf:
                    try:
                        with open(report_output_pdf, "rb") as f:
                            st.download_button(
                                "📑 PDF",
                                f.read(),
                                file_name=report_output_pdf.split("/")[-1],
                                mime="application/pdf",
                                key="btn_download_pdf",
                            )
                    except:
                        st.warning("PDF não disponível")
                else:
                    st.info("PDF indisponível")

            with col4:
                # Download MD
                if report_output_md:
                    try:
                        with open(report_output_md, "r", encoding="utf-8") as f:
                            st.download_button(
                                "📝 MD",
                                f.read(),
                                file_name=report_output_md.split("/")[-1],
                                mime="text/markdown",
                                key="btn_download_md",
                            )
                    except:
                        st.warning("MD não disponível")
                else:
                    st.info("MD indisponível")

            # Mostrar conteúdo se ativado
            if st.session_state.get("show_report_content"):
                try:
                    # Preferir MD se disponível
                    if report_output_md:
                        with open(report_output_md, "r", encoding="utf-8") as f:
                            content = f.read()
                    else:
                        from docx import Document

                        doc = Document(report_output)
                        content = "\n".join(
                            [p.text for p in doc.paragraphs if p.text.strip()]
                        )

                    st.markdown("---")
                    st.markdown("### 📋 Conteúdo do Relatório")

                    # Editor de texto para alterar conteúdo
                    edited_content = st.text_area(
                        "Você pode editar o conteúdo do relatório abaixo:",
                        value=content,
                        height=400,
                        key="report_editor",
                    )

                    # Botões de ação após edição
                    col_save, col_preview = st.columns(2)

                    with col_save:
                        if st.button("💾 Salvar Alterações", key="btn_save_edit"):
                            doc_edit = Document()
                            for line in edited_content.split("\n"):
                                if line.strip().startswith("#"):
                                    doc_edit.add_heading(
                                        line.replace("#", "").strip(), 1
                                    )
                                else:
                                    doc_edit.add_paragraph(line)
                            doc_edit.save(report_output)
                            st.success("✅ Alterações salvas!")

                    with col_preview:
                        if st.button("👁️ Pré-visualizar", key="btn_preview"):
                            st.markdown("### 👁️ Preview")
                            st.markdown(edited_content)

                    st.markdown("---")
                    if st.button("🔄 Novo Relatório", key="btn_new_report"):
                        st.session_state.conversation_stage = "greeting"
                        st.session_state.report_data = {
                            "status": None,
                            "output": None,
                            "output_md": None,
                            "output_pdf": None,
                        }
                        st.session_state.report_processing_started = False
                        st.session_state.messages = []
                        st.session_state.show_report_content = False
                        st.session_state.processed_doc_files = []
                        st.rerun()

                except Exception as e:
                    st.error(f"Erro ao carregar relatório: {str(e)}")


def render_files_panel():
    """Render uploaded files panel"""
    has_files = (
        st.session_state.report_data.get("test_file") or st.session_state.uploaded_files
    )

    if has_files:
        with st.expander("📁 Arquivos Carregados", expanded=True):
            if st.session_state.report_data.get("test_file"):
                st.markdown("**📄 Documento:**")
                st.code(st.session_state.report_data["test_file"])

            if st.session_state.uploaded_files:
                st.markdown("**📄 Documentos:**")
                for f in st.session_state.uploaded_files:
                    st.write(f"- {f['name']}")


def render_step_indicator():
    """Render step indicator for current flow"""
    stage = st.session_state.conversation_stage

    steps = {
        "greeting": "👋 Saudação",
        "collecting_name": "📛 Identificação",
        "ready": "🎯 Pronto",
        "report_started": "📊 Iniciando Relatório",
        "report_collecting": "📝 Coletando Informações",
        "report_generating": "⚙️ Gerando Relatório",
        "report_completed": "✅ Relatório Pronto",
    }

    current_step = steps.get(stage, stage)

    st.markdown("### Fluxo Atual")
    for s, label in steps.items():
        if s == stage:
            st.markdown(f"- **{label}** ←")
        else:
            st.markdown(f"- {label}")


# ============= MAIN =============
def main():
    """Main function"""
    # Render sidebar
    render_sidebar()

    # Render progress indicator
    render_progress_indicator()

    # Main content area
    col_main, col_status = st.columns([3, 1])

    with col_main:
        render_chat()

    with col_status:
        render_step_indicator()

    # Status panel
    render_status_panel()

    # Report panel (view, edit, export)
    render_report_panel()

    # Files panel
    render_files_panel()

    # Report history in main area
    render_report_history()


if __name__ == "__main__":
    main()
