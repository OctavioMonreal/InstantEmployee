import streamlit as st
import anthropic
import os
import json
from interview_protocol import InterviewProtocol
from workspace_generator import generate_workspace
from employee_engine import EmployeeEngine

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACES_DIR = os.path.join(BASE_DIR, "workspaces")
STATE_FILE = os.path.join(WORKSPACES_DIR, ".session_state.json")
PDF_STAGING = os.path.join(WORKSPACES_DIR, ".staging")

st.set_page_config(
    page_title="InstantEmployee",
    page_icon="👤",
    layout="centered",
    initial_sidebar_state="expanded",
)

INTERVIEW_CSS = """
<style>
    .stApp { background-color: #e8f0fe; }
    .stChatMessage [data-testid="chatAvatarIcon-assistant"] { background-color: #1a73e8; }
    .stChatMessage [data-testid="chatAvatarIcon-user"] { background-color: #5f6368; }
    div[data-testid="stChatMessage"] { border-radius: 16px; margin-bottom: 8px; }
    .main-header {
        background: linear-gradient(135deg, #1a73e8, #4285f4);
        color: white; padding: 16px 24px; border-radius: 12px;
        margin-bottom: 20px; text-align: center;
    }
    .main-header h2 { margin: 0; color: white; }
    .main-header p { margin: 4px 0 0 0; opacity: 0.9; color: white; }
</style>
"""

EMPLOYEE_CSS = """
<style>
    .stApp { background-color: #e8f5e9; }
    .stChatMessage [data-testid="chatAvatarIcon-assistant"] { background-color: #2e7d32; }
    .stChatMessage [data-testid="chatAvatarIcon-user"] { background-color: #5f6368; }
    div[data-testid="stChatMessage"] { border-radius: 16px; margin-bottom: 8px; }
    .main-header {
        background: linear-gradient(135deg, #2e7d32, #43a047);
        color: white; padding: 16px 24px; border-radius: 12px;
        margin-bottom: 20px; text-align: center;
    }
    .main-header h2 { margin: 0; color: white; }
    .main-header p { margin: 4px 0 0 0; opacity: 0.9; color: white; }
</style>
"""


# ============================================================
#  HELPERS
# ============================================================
def get_existing_employees():
    employees = []
    if not os.path.isdir(WORKSPACES_DIR):
        return employees
    for name in sorted(os.listdir(WORKSPACES_DIR)):
        path = os.path.join(WORKSPACES_DIR, name)
        if not os.path.isdir(path) or name.startswith("."):
            continue
        title = name.replace("-", " ").title()
        claude_md = os.path.join(path, "CLAUDE.md")
        if os.path.exists(claude_md):
            with open(claude_md) as f:
                first_line = f.readline().strip()
                if first_line.startswith("#"):
                    title = first_line.lstrip("# ").strip()
                    for suffix in [
                        " — Complete Job Manual",
                        " - Complete Job Manual",
                        " — Job Manual",
                        " - Job Manual",
                    ]:
                        if title.endswith(suffix):
                            title = title[: -len(suffix)]
        employees.append({"name": name, "title": title, "path": path})
    return employees


def save_session():
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    pdf_manifest = []
    if st.session_state.uploaded_pdfs:
        os.makedirs(PDF_STAGING, exist_ok=True)
        for pdf in st.session_state.uploaded_pdfs:
            staging_path = os.path.join(PDF_STAGING, pdf["filename"])
            with open(staging_path, "wb") as f:
                f.write(pdf["data"])
            pdf_manifest.append(
                {"filename": pdf["filename"], "sent": pdf.get("sent", False)}
            )
    state = {
        "phase": st.session_state.phase,
        "interview_display": st.session_state.interview_display,
        "interview_api": st.session_state.interview_api,
        "employee_display": st.session_state.employee_display,
        "workspace_path": st.session_state.workspace_path,
        "role_name": st.session_state.role_name,
        "role_title": st.session_state.role_title,
        "interview_complete": st.session_state.interview_complete,
        "welcome_shown": st.session_state.welcome_shown,
        "pdf_manifest": pdf_manifest,
    }
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def load_session():
    if not os.path.exists(STATE_FILE):
        return False
    with open(STATE_FILE) as f:
        state = json.load(f)
    st.session_state.phase = state["phase"]
    st.session_state.interview_display = state["interview_display"]
    st.session_state.interview_api = state["interview_api"]
    st.session_state.employee_display = state["employee_display"]
    st.session_state.workspace_path = state["workspace_path"]
    st.session_state.role_name = state["role_name"]
    st.session_state.role_title = state["role_title"]
    st.session_state.interview_complete = state["interview_complete"]
    st.session_state.welcome_shown = state.get("welcome_shown", True)
    st.session_state.uploaded_pdfs = []
    for entry in state.get("pdf_manifest", []):
        staging_path = os.path.join(PDF_STAGING, entry["filename"])
        if os.path.exists(staging_path):
            with open(staging_path, "rb") as f:
                st.session_state.uploaded_pdfs.append(
                    {
                        "filename": entry["filename"],
                        "data": f.read(),
                        "sent": entry.get("sent", False),
                    }
                )
    st.session_state.protocol = InterviewProtocol()
    if (
        state["phase"] == "employee"
        and state["workspace_path"]
        and os.path.isdir(state["workspace_path"])
    ):
        st.session_state.engine = EmployeeEngine(state["workspace_path"])
    else:
        st.session_state.engine = None
    return True


def reset_to_new_interview():
    if os.path.exists(STATE_FILE):
        os.remove(STATE_FILE)
    for key in list(st.session_state.keys()):
        del st.session_state[key]


def switch_to_employee(workspace_path, role_name, role_title):
    st.session_state.phase = "employee"
    st.session_state.workspace_path = workspace_path
    st.session_state.role_name = role_name
    st.session_state.role_title = role_title
    st.session_state.engine = EmployeeEngine(workspace_path)
    st.session_state.employee_display = []
    intro = st.session_state.engine.get_introduction()
    st.session_state.employee_display.append(
        {"role": "assistant", "content": intro}
    )
    st.session_state.interview_complete = True
    st.session_state.welcome_shown = True
    save_session()


def auto_complete_interview(role_description):
    client = anthropic.Anthropic()
    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=4096,
        system=(
            "You are a small business owner being interviewed about a role you need filled. "
            "Give a comprehensive but simple description of the role. Cover:\n"
            "- What this person does daily (5-8 specific, practical tasks)\n"
            "- What excellent work looks like\n"
            "- What unacceptable work looks like\n"
            "- Things they should NEVER do\n"
            "- When they should ask you before acting\n"
            "- Your company's tone: professional but friendly\n\n"
            "Keep everything straightforward. This is a small business, not a corporation. "
            "Be specific and practical. No jargon."
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    f"Describe everything about the '{role_description}' role you need. "
                    "Be specific about daily tasks, quality standards, rules, and when "
                    "they should check with you."
                ),
            }
        ],
    )

    employer_details = response.content[0].text

    conversation = [
        {"role": "user", "content": f"I need a {role_description}"},
        {
            "role": "assistant",
            "content": (
                "Tell me everything about this role -- what they do daily, "
                "what good work looks like, any rules they must follow, "
                "and when they should check with you."
            ),
        },
        {"role": "user", "content": employer_details},
        {
            "role": "assistant",
            "content": (
                "I have a clear and complete picture of what you need. "
                "Your employee is ready to be created. [INTERVIEW_COMPLETE]"
            ),
        },
    ]
    return conversation


# ============================================================
#  STATE INITIALIZATION
# ============================================================
if "phase" not in st.session_state:
    if not load_session():
        st.session_state.phase = "interview"
        st.session_state.interview_display = []
        st.session_state.interview_api = []
        st.session_state.employee_display = []
        st.session_state.uploaded_pdfs = []
        st.session_state.workspace_path = None
        st.session_state.role_name = None
        st.session_state.role_title = None
        st.session_state.interview_complete = False
        st.session_state.protocol = InterviewProtocol()
        st.session_state.engine = None
        st.session_state.welcome_shown = False

if not os.environ.get("ANTHROPIC_API_KEY"):
    st.error("Please set your ANTHROPIC_API_KEY environment variable.")
    st.stop()


# ============================================================
#  SIDEBAR: EMPLOYEE SELECTOR
# ============================================================
with st.sidebar:
    st.markdown("### 👥 Your Employees")
    employees = get_existing_employees()

    if employees:
        for emp in employees:
            is_active = (
                st.session_state.phase == "employee"
                and st.session_state.workspace_path == emp["path"]
            )
            label = f"{'🟢 ' if is_active else '👤 '}{emp['title']}"
            if st.button(label, key=f"emp_{emp['name']}", use_container_width=True):
                if not is_active:
                    switch_to_employee(emp["path"], emp["name"], emp["title"])
                    st.rerun()
    else:
        st.caption("No employees yet. Create your first one below.")

    st.markdown("---")
    if st.button("➕ Hire New Employee", use_container_width=True, type="primary"):
        reset_to_new_interview()
        st.rerun()


# ============================================================
#  INTERVIEW PHASE (Full Interview)
# ============================================================
def render_interview():
    st.markdown(INTERVIEW_CSS, unsafe_allow_html=True)
    st.markdown(
        '<div class="main-header">'
        "<h2>InstantEmployee</h2>"
        "<p>Hiring Consultant</p>"
        "</div>",
        unsafe_allow_html=True,
    )

    if not st.session_state.welcome_shown:
        st.session_state.interview_display.append(
            {"role": "assistant", "content": InterviewProtocol.WELCOME_MESSAGE}
        )
        st.session_state.welcome_shown = True
        save_session()

    for msg in st.session_state.interview_display:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # PDF upload in sidebar
    with st.sidebar:
        st.markdown("### 📎 Upload Documents")
        st.caption("Upload any PDF documents your employee would need.")
        uploaded_file = st.file_uploader(
            "Upload PDF",
            type=["pdf"],
            key="interview_pdf_upload",
            label_visibility="collapsed",
        )
        if uploaded_file:
            pdf_entry = {
                "filename": uploaded_file.name,
                "data": uploaded_file.getvalue(),
            }
            if not any(
                p["filename"] == uploaded_file.name
                for p in st.session_state.uploaded_pdfs
            ):
                st.session_state.uploaded_pdfs.append(pdf_entry)
                st.success(f"Uploaded: {uploaded_file.name}")
                save_session()

        if st.session_state.uploaded_pdfs:
            st.markdown("**Uploaded files:**")
            for p in st.session_state.uploaded_pdfs:
                st.markdown(f"- 📄 {p['filename']}")

    # Transition button
    if st.session_state.interview_complete:
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button(
                "✅ Your employee is ready. Start working.",
                use_container_width=True,
                type="primary",
            ):
                _create_employee()
        return

    # Chat input
    if user_input := st.chat_input("Type your answer..."):
        st.session_state.interview_display.append(
            {"role": "user", "content": user_input}
        )
        with st.chat_message("user"):
            st.markdown(user_input)

        # Add PDF context to API message
        pdf_note = ""
        if st.session_state.uploaded_pdfs:
            new_pdfs = [
                p["filename"]
                for p in st.session_state.uploaded_pdfs
                if not p.get("sent")
            ]
            if new_pdfs:
                pdf_note = "\n\n[Documents uploaded: " + ", ".join(new_pdfs) + "]"
                for p in st.session_state.uploaded_pdfs:
                    p["sent"] = True

        st.session_state.interview_api.append(
            {"role": "user", "content": user_input + pdf_note}
        )

        # Stream Claude's response
        with st.chat_message("assistant"):
            try:
                placeholder = st.empty()
                full_response = ""

                for chunk in st.session_state.protocol.stream_response(
                    st.session_state.interview_api
                ):
                    full_response += chunk
                    display = full_response.replace("[INTERVIEW_COMPLETE]", "")
                    placeholder.markdown(display + "▌")

                display_text, is_complete, raw_text = (
                    st.session_state.protocol.get_last_response_info()
                )
                placeholder.markdown(display_text)
            except Exception:
                display_text = "I had a brief interruption. Could you repeat that last answer?"
                raw_text = display_text
                is_complete = False
                placeholder.markdown(display_text)

        st.session_state.interview_display.append(
            {"role": "assistant", "content": display_text}
        )
        st.session_state.interview_api.append(
            {"role": "assistant", "content": raw_text}
        )

        if is_complete:
            st.session_state.interview_complete = True

        save_session()

        if is_complete:
            st.rerun()


def _create_employee():
    with st.spinner("Setting up your employee's workspace... This may take a moment."):
        progress = st.empty()

        def progress_callback(msg):
            progress.caption(msg)

        try:
            role_name, role_title, workspace_path, files = generate_workspace(
                st.session_state.interview_api,
                st.session_state.uploaded_pdfs,
                progress_callback=progress_callback,
            )

            st.session_state.workspace_path = workspace_path
            st.session_state.role_name = role_name
            st.session_state.role_title = role_title
            st.session_state.engine = EmployeeEngine(workspace_path)
            st.session_state.phase = "employee"

            intro = st.session_state.engine.get_introduction()
            st.session_state.employee_display = [
                {"role": "assistant", "content": intro}
            ]
        except Exception:
            st.error(
                "There was an issue setting up the workspace. "
                "Please click the button again to retry."
            )
            return

    save_session()
    st.rerun()


# ============================================================
#  EMPLOYEE PHASE
# ============================================================
def render_employee():
    st.markdown(EMPLOYEE_CSS, unsafe_allow_html=True)
    role_title = st.session_state.role_title or "Your Employee"
    st.markdown(
        f'<div class="main-header">'
        f"<h2>{role_title}</h2>"
        f"<p>Your Employee</p>"
        f"</div>",
        unsafe_allow_html=True,
    )

    if st.session_state.engine is None and st.session_state.workspace_path:
        st.session_state.engine = EmployeeEngine(st.session_state.workspace_path)
        if not st.session_state.employee_display:
            intro = st.session_state.engine.get_introduction()
            st.session_state.employee_display.append(
                {"role": "assistant", "content": intro}
            )
            save_session()

    for msg in st.session_state.employee_display:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if "files" in msg:
                for f in msg["files"]:
                    if os.path.exists(f["path"]):
                        with open(f["path"], "rb") as fh:
                            st.download_button(
                                f"📥 Download: {f['filename']}",
                                data=fh.read(),
                                file_name=f["filename"],
                                mime="application/pdf",
                            )

    with st.sidebar:
        st.markdown("### 📎 Upload Documents")
        uploaded_file = st.file_uploader(
            "Upload PDF",
            type=["pdf"],
            key="employee_pdf_upload",
            label_visibility="collapsed",
        )

    if user_input := st.chat_input("Ask your employee anything..."):
        pdf_data = None
        if uploaded_file:
            pdf_data = {
                "filename": uploaded_file.name,
                "data": uploaded_file.getvalue(),
            }

        st.session_state.employee_display.append(
            {"role": "user", "content": user_input}
        )
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Working on it..."):
                response_text, created_files = st.session_state.engine.send_message(
                    user_input, pdf_data=pdf_data
                )
            st.markdown(response_text)
            for f in created_files:
                if os.path.exists(f["path"]):
                    with open(f["path"], "rb") as fh:
                        st.download_button(
                            f"📥 Download: {f['filename']}",
                            data=fh.read(),
                            file_name=f["filename"],
                            mime="application/pdf",
                        )

        msg_entry = {"role": "assistant", "content": response_text}
        if created_files:
            msg_entry["files"] = created_files
        st.session_state.employee_display.append(msg_entry)
        save_session()


# ============================================================
#  MAIN
# ============================================================
if st.session_state.phase == "interview":
    render_interview()
else:
    render_employee()
