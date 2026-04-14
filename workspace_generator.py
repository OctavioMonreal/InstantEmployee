import anthropic
import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACES_DIR = os.path.join(BASE_DIR, "workspaces")

GENERATION_SYSTEM_PROMPT = """You are a workspace architect. Based on an interview conversation between a hiring consultant and an employer, you must create a complete workspace for an AI employee.

The workspace is a folder structure with markdown files. It IS the employee's brain — everything they know about their job lives in these files.

## Workspace Structure

You must create files in this structure:
- CLAUDE.md — The employee's complete job manual. Include: role title, role overview, daily tasks (bulleted), success criteria, guardrails (things to never do), approval gates (when to ask the boss).
- CONTEXT.md — A routing table mapping task types to stages.
- _config/standards.md — Company voice, rules, standards, compliance requirements.
- stages/NN-[task-type]/CONTEXT.md — Step-by-step instructions for how to do each type of task the role handles. Create one stage per distinct task type.
- Create references/ and output/ directories for each stage, and errors/ at the root.

## Rules
- Write in plain business English. No technical jargon.
- Be thorough — the employee will ONLY know what's in these files.
- Create as many stages as the role needs. Each stage = one type of task.
- Stage names should be descriptive: 01-property-listings, 02-market-analysis, etc.
- The CLAUDE.md should be comprehensive — it's the core job description.

Use the provided tools to create each file. Call set_role_info FIRST to establish the role name, then create_file for each file, then create_directory for empty directories."""

TOOLS = [
    {
        "name": "set_role_info",
        "description": "Set the role name and title. Call this FIRST before creating files.",
        "input_schema": {
            "type": "object",
            "properties": {
                "role_name": {
                    "type": "string",
                    "description": "URL-safe slug for the directory name, e.g. 'real-estate-agent'",
                },
                "role_title": {
                    "type": "string",
                    "description": "Human-readable title, e.g. 'Real Estate Agent'",
                },
            },
            "required": ["role_name", "role_title"],
        },
    },
    {
        "name": "create_file",
        "description": "Create a file in the workspace with the given content.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Relative path from workspace root, e.g. 'CLAUDE.md' or 'stages/01-listings/CONTEXT.md'",
                },
                "content": {
                    "type": "string",
                    "description": "The full file content",
                },
            },
            "required": ["path", "content"],
        },
    },
    {
        "name": "create_directory",
        "description": "Create an empty directory in the workspace.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Relative directory path, e.g. 'stages/01-listings/output'",
                },
            },
            "required": ["path"],
        },
    },
]


def _format_conversation(messages):
    lines = []
    for msg in messages:
        role = "Employer" if msg["role"] == "user" else "Hiring Consultant"
        content = msg["content"] if isinstance(msg["content"], str) else str(msg["content"])
        lines.append(f"**{role}:** {content}")
    return "\n\n".join(lines)


def generate_workspace(conversation, uploaded_pdfs=None, progress_callback=None):
    client = anthropic.Anthropic()
    os.makedirs(WORKSPACES_DIR, exist_ok=True)

    conv_text = _format_conversation(conversation)
    user_prompt = (
        "Here is the complete interview conversation. "
        "Generate the workspace now.\n\n"
        f"{conv_text}"
    )

    if uploaded_pdfs:
        pdf_list = ", ".join(p["filename"] for p in uploaded_pdfs)
        user_prompt += f"\n\nThe employer also uploaded these documents: {pdf_list}"

    messages = [{"role": "user", "content": user_prompt}]

    role_name = None
    role_title = None
    workspace_path = None
    created_files = []

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=16384,
        system=GENERATION_SYSTEM_PROMPT,
        tools=TOOLS,
        messages=messages,
    )

    while True:
        has_tool_use = False
        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                has_tool_use = True
                name = block.name
                inp = block.input

                if name == "set_role_info":
                    role_name = inp["role_name"]
                    role_title = inp["role_title"]
                    workspace_path = os.path.join(WORKSPACES_DIR, role_name)
                    os.makedirs(workspace_path, exist_ok=True)
                    if progress_callback:
                        progress_callback(f"Creating workspace for: {role_title}")
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": f"Workspace directory created: {role_name}/",
                        }
                    )

                elif name == "create_file":
                    if not workspace_path:
                        tool_results.append(
                            {
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": "Error: call set_role_info first",
                                "is_error": True,
                            }
                        )
                        continue
                    file_path = os.path.join(workspace_path, inp["path"])
                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    with open(file_path, "w") as f:
                        f.write(inp["content"])
                    created_files.append(inp["path"])
                    if progress_callback:
                        progress_callback(f"Created: {inp['path']}")
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": f"File created: {inp['path']}",
                        }
                    )

                elif name == "create_directory":
                    if not workspace_path:
                        tool_results.append(
                            {
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": "Error: call set_role_info first",
                                "is_error": True,
                            }
                        )
                        continue
                    dir_path = os.path.join(workspace_path, inp["path"])
                    os.makedirs(dir_path, exist_ok=True)
                    if progress_callback:
                        progress_callback(f"Created directory: {inp['path']}")
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": f"Directory created: {inp['path']}",
                        }
                    )

        if not has_tool_use:
            break

        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})

        response = client.messages.create(
            model="claude-opus-4-6",
            max_tokens=16384,
            system=GENERATION_SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

    # Copy uploaded PDFs to references/
    if uploaded_pdfs and workspace_path:
        refs_dir = os.path.join(workspace_path, "references")
        os.makedirs(refs_dir, exist_ok=True)
        for pdf in uploaded_pdfs:
            dest = os.path.join(refs_dir, pdf["filename"])
            with open(dest, "wb") as f:
                f.write(pdf["data"])
            created_files.append(f"references/{pdf['filename']}")

    return role_name, role_title, workspace_path, created_files
