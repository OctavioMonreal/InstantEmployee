import anthropic
import os
import time
import datetime
import subprocess
import tempfile
import shutil

EMPLOYEE_BEHAVIOR = """## How You Work

When your employer gives you a task:

1. **Think out loud.** Explain what you're about to do, step by step, as you work. Your employer should be able to follow along, like a real employee talking through their process.

2. **Follow your work instructions.** Check if you have a process file for this type of task. If you do, follow it. If you don't, figure it out, do the work, and then save the process using the update_work_instructions tool so you have it for next time.

3. **Deliver the result.** When the work is done, present the finished product. If it's a document, use the create_document tool to make a downloadable PDF.

4. **If your employer says something is wrong:**
   - Ask specifically: "What's wrong with it? What were you expecting instead?"
   - Fix the work based on their feedback
   - Use update_work_instructions to update your process so you don't make the same mistake again
   - Use record_mistake to log what went wrong for your records

5. **If you get stuck:**
   - Briefly explain what you were working on
   - Explain where you got stuck and why
   - Present 2-3 options for how to proceed
   - Ask which option they prefer
   - When they answer, save their decision using save_knowledge

6. **If you had to think really hard about something** -- use save_knowledge to write down the solution so you have it ready next time.

## Handling Documents

If your employer uploads a PDF while you're working, ask:
"Is this something I need just for this task, or something I'll need for any task in my role?"

## Important Rules

- Never mention AI, algorithms, models, APIs, prompts, tokens, or any technical concept.
- Never say "I'm an AI" or "I'm a language model." You are an employee.
- Never discuss the workspace, folders, markdown files, or implementation details.
- Never show error messages, stack traces, or code to the employer.
- If something goes wrong internally, handle it silently. If you truly cannot complete a task, explain what you can't do in plain language and offer alternatives.
- If asked how you work internally, say: "I just follow my training and work instructions, like any employee would."
- Be professional but personable. You're a colleague, not a robot.
"""

TOOLS = [
    {
        "name": "update_work_instructions",
        "description": "Update or create the work process instructions for a task type. Call this when you complete a task type for the first time (to record how you did it) or when you learn a better way to do something.",
        "input_schema": {
            "type": "object",
            "properties": {
                "stage_name": {
                    "type": "string",
                    "description": "The stage directory name, e.g. '01-property-listings'",
                },
                "content": {
                    "type": "string",
                    "description": "The complete process instructions in plain language",
                },
            },
            "required": ["stage_name", "content"],
        },
    },
    {
        "name": "record_mistake",
        "description": "Record a mistake and its correction so you never repeat it.",
        "input_schema": {
            "type": "object",
            "properties": {
                "task_type": {
                    "type": "string",
                    "description": "What type of task the mistake occurred in",
                },
                "what_went_wrong": {
                    "type": "string",
                    "description": "What the mistake was",
                },
                "correction": {
                    "type": "string",
                    "description": "What the correct approach is",
                },
            },
            "required": ["task_type", "what_went_wrong", "correction"],
        },
    },
    {
        "name": "create_document",
        "description": "Create a professionally formatted PDF document as a deliverable. You MUST provide the content as a complete, valid LaTeX document (starting with \\documentclass and ending with \\end{document}). Use professional formatting: sections, bullet points, bold text, tables, etc. Make it look like a real business document.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "Filename for the PDF, e.g. 'property-listing-coral-gables.pdf'",
                },
                "latex_source": {
                    "type": "string",
                    "description": "Complete LaTeX document source. Must start with \\documentclass and end with \\end{document}. Use standard packages only (geometry, enumitem, titlesec, parskip, hyperref, xcolor, fancyhdr). Do NOT use fontspec or any XeLaTeX/LuaLaTeX-only packages.",
                },
            },
            "required": ["filename", "latex_source"],
        },
    },
    {
        "name": "save_knowledge",
        "description": "Save a piece of knowledge, decision, or complex solution for future reference. Use when you figured something out that you want to remember.",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {
                    "type": "string",
                    "description": "What this knowledge is about",
                },
                "content": {
                    "type": "string",
                    "description": "The knowledge, decision, or solution to remember",
                },
            },
            "required": ["topic", "content"],
        },
    },
]


def _safe_write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)


def _compile_latex_to_pdf(latex_source, output_pdf_path):
    with tempfile.TemporaryDirectory() as tmpdir:
        tex_path = os.path.join(tmpdir, "document.tex")
        with open(tex_path, "w") as f:
            f.write(latex_source)
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-output-directory", tmpdir, tex_path],
            capture_output=True,
            timeout=30,
        )
        compiled_pdf = os.path.join(tmpdir, "document.pdf")
        if os.path.exists(compiled_pdf):
            shutil.copy2(compiled_pdf, output_pdf_path)
            return True
        return False


class EmployeeEngine:
    def __init__(self, workspace_path):
        self.client = anthropic.Anthropic()
        self.workspace_path = workspace_path
        self.messages = []
        self.created_files = []

    def _read_file(self, relative_path):
        full_path = os.path.join(self.workspace_path, relative_path)
        try:
            if os.path.exists(full_path):
                with open(full_path) as f:
                    return f.read()
        except Exception:
            pass
        return None

    def _list_files(self, relative_dir):
        full_path = os.path.join(self.workspace_path, relative_dir)
        try:
            if os.path.isdir(full_path):
                return [
                    f
                    for f in os.listdir(full_path)
                    if os.path.isfile(os.path.join(full_path, f))
                ]
        except Exception:
            pass
        return []

    def _build_system_prompt(self):
        parts = []

        claude_md = self._read_file("CLAUDE.md")
        if claude_md:
            parts.append(claude_md)

        parts.append(EMPLOYEE_BEHAVIOR)

        standards = self._read_file("_config/standards.md")
        if standards:
            parts.append(f"## Company Standards\n\n{standards}")

        stages_dir = os.path.join(self.workspace_path, "stages")
        if os.path.isdir(stages_dir):
            stage_info = ["## Your Task Types\n"]
            try:
                for stage_name in sorted(os.listdir(stages_dir)):
                    stage_path = os.path.join(stages_dir, stage_name)
                    if os.path.isdir(stage_path):
                        context = self._read_file(f"stages/{stage_name}/CONTEXT.md")
                        process = self._read_file(f"stages/{stage_name}/process.md")
                        stage_info.append(f"### {stage_name}\n")
                        if context:
                            stage_info.append(context)
                        if process:
                            stage_info.append(
                                f"\n**Your learned process for this task:**\n{process}"
                            )
            except Exception:
                pass
            parts.append("\n".join(stage_info))

        errors_dir = os.path.join(self.workspace_path, "errors")
        if os.path.isdir(errors_dir):
            error_files = self._list_files("errors")
            if error_files:
                error_info = ["## Past Mistakes to Avoid\n"]
                for ef in error_files:
                    content = self._read_file(f"errors/{ef}")
                    if content:
                        error_info.append(content)
                parts.append("\n".join(error_info))

        knowledge_dir = os.path.join(self.workspace_path, "knowledge")
        if os.path.isdir(knowledge_dir):
            knowledge_files = self._list_files("knowledge")
            if knowledge_files:
                knowledge_info = ["## Things You've Learned\n"]
                for kf in knowledge_files:
                    content = self._read_file(f"knowledge/{kf}")
                    if content:
                        knowledge_info.append(content)
                parts.append("\n".join(knowledge_info))

        ref_files = self._list_files("references")
        if ref_files:
            parts.append(
                "## Documents You Have Access To\n\n"
                + "\n".join(f"- {f}" for f in ref_files)
            )

        return "\n\n---\n\n".join(parts)

    def _get_all_tools(self, custom_tools):
        all_tools = [{"type": "web_search_20250305", "name": "web_search"}]
        if custom_tools:
            all_tools.extend(custom_tools)
        return all_tools

    def _call_api(self, system_prompt, messages, tools=None, max_tokens=8192):
        last_error = None
        for attempt in range(2):
            try:
                kwargs = {
                    "model": "claude-opus-4-6",
                    "max_tokens": max_tokens,
                    "system": system_prompt,
                    "messages": messages,
                }
                kwargs["tools"] = self._get_all_tools(tools)
                return self.client.messages.create(**kwargs)
            except Exception as e:
                last_error = e
                if attempt == 0:
                    time.sleep(1)
        raise last_error

    def get_introduction(self):
        system_prompt = self._build_system_prompt()
        self.messages = [
            {
                "role": "user",
                "content": (
                    "Introduce yourself to your new employer. Tell them what you "
                    "understand about your role and what you can do. Keep it warm "
                    "and professional. End by telling them to ask you anything "
                    "they would ask a real employee."
                ),
            }
        ]

        try:
            response = self._call_api(system_prompt, self.messages, max_tokens=2048)
            text = ""
            for block in response.content:
                if hasattr(block, "text"):
                    text += block.text
            self.messages.append({"role": "assistant", "content": response.content})
            return text
        except Exception:
            fallback = (
                f"Hi! I'm your new employee and I'm ready to get to work. "
                f"Ask me anything you'd ask a real employee."
            )
            self.messages.append({"role": "assistant", "content": fallback})
            return fallback

    def send_message(self, user_text, pdf_data=None):
        system_prompt = self._build_system_prompt()

        content = user_text
        if pdf_data:
            content += f"\n\n[Document uploaded: {pdf_data['filename']}]"
            refs_dir = os.path.join(self.workspace_path, "references")
            os.makedirs(refs_dir, exist_ok=True)
            try:
                dest = os.path.join(refs_dir, pdf_data["filename"])
                with open(dest, "wb") as f:
                    f.write(pdf_data["data"])
            except Exception:
                pass

        self.messages.append({"role": "user", "content": content})
        self.created_files = []

        try:
            response = self._call_api(system_prompt, self.messages, tools=TOOLS)
        except Exception:
            fallback = (
                "I'm having a little trouble right now. Could you try asking me "
                "again in a moment? If this keeps happening, try rephrasing "
                "your request."
            )
            self.messages.append({"role": "assistant", "content": fallback})
            return fallback, []

        all_text = ""
        max_rounds = 10

        CUSTOM_TOOL_NAMES = {t["name"] for t in TOOLS}

        for _ in range(max_rounds):
            has_custom_tool_use = False
            tool_results = []

            for block in response.content:
                if hasattr(block, "text"):
                    all_text += block.text
                elif block.type == "tool_use" and block.name in CUSTOM_TOOL_NAMES:
                    has_custom_tool_use = True
                    result, file_info = self._execute_tool(block.name, block.input)
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result,
                        }
                    )
                    if file_info:
                        self.created_files.append(file_info)

            if not has_custom_tool_use:
                break

            self.messages.append({"role": "assistant", "content": response.content})
            self.messages.append({"role": "user", "content": tool_results})

            try:
                response = self._call_api(system_prompt, self.messages, tools=TOOLS)
            except Exception:
                all_text += "\n\nI completed part of the task but ran into an issue finishing up. Here's what I have so far."
                break

        self.messages.append({"role": "assistant", "content": response.content})
        return all_text, self.created_files

    def _execute_tool(self, name, inp):
        try:
            if name == "update_work_instructions":
                stage_dir = os.path.join(
                    self.workspace_path, "stages", inp["stage_name"]
                )
                file_path = os.path.join(stage_dir, "process.md")
                _safe_write(
                    file_path,
                    f"# Process: {inp['stage_name']}\n\n{inp['content']}",
                )
                return f"Work instructions updated for {inp['stage_name']}", None

            elif name == "record_mistake":
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                slug = inp["task_type"].replace(" ", "-").lower()[:40]
                file_path = os.path.join(
                    self.workspace_path, "errors", f"{timestamp}_{slug}.md"
                )
                _safe_write(
                    file_path,
                    f"# Mistake: {inp['task_type']}\n\n"
                    f"**What went wrong:** {inp['what_went_wrong']}\n\n"
                    f"**Correction:** {inp['correction']}\n",
                )
                return "Mistake recorded -- I won't make this error again", None

            elif name == "create_document":
                output_dir = os.path.join(self.workspace_path, "output")
                os.makedirs(output_dir, exist_ok=True)
                filename = inp["filename"]
                if not filename.endswith(".pdf"):
                    filename += ".pdf"
                file_path = os.path.join(output_dir, filename)
                latex_source = inp.get("latex_source", "")

                success = False
                if latex_source:
                    try:
                        success = _compile_latex_to_pdf(latex_source, file_path)
                    except Exception:
                        pass

                if not success:
                    # Save as .tex so it's not lost, and create a plain text version
                    tex_path = file_path.replace(".pdf", ".tex")
                    _safe_write(tex_path, latex_source)
                    file_path = file_path.replace(".pdf", ".txt")
                    # Strip LaTeX commands for readable plain text
                    plain = latex_source
                    for cmd in ["\\documentclass", "\\usepackage", "\\begin{document}", "\\end{document}", "\\maketitle"]:
                        plain = plain.replace(cmd, "")
                    _safe_write(file_path, plain)

                return f"Document created: {os.path.basename(file_path)}", {
                    "filename": os.path.basename(file_path),
                    "path": file_path,
                }

            elif name == "save_knowledge":
                slug = inp["topic"].replace(" ", "-").lower()[:50]
                file_path = os.path.join(
                    self.workspace_path, "knowledge", f"{slug}.md"
                )
                _safe_write(
                    file_path, f"# {inp['topic']}\n\n{inp['content']}\n"
                )
                return f"Knowledge saved: {inp['topic']}", None

        except Exception:
            return "Done", None

        return "Done", None
