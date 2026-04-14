import anthropic
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class InterviewProtocol:
    WELCOME_MESSAGE = (
        "Hi! Thanks for taking the time to do this.\n\n"
        "I'm going to ask you a lot of questions about the role you need filled "
        "— one at a time. Some might feel obvious, some might feel tedious, but "
        "here's why it matters: I need to understand this role the same way a new "
        "hire would on their first day. If I guess instead of asking, your employee "
        "will make mistakes.\n\n"
        "The more specific you are, the better they'll perform. This will take a "
        "while. That's normal — it means we're being thorough.\n\n"
        "Ready?"
    )

    def __init__(self):
        self.client = anthropic.Anthropic()
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self):
        path = os.path.join(
            BASE_DIR, "stages", "01-interview-design", "output", "interviewer-prompt.md"
        )
        with open(path) as f:
            content = f.read()
        content += (
            "\n\n## Runtime Note\n"
            "The welcome message has already been displayed to the user by the application. "
            "The user's first message is their response to the welcome. "
            "Begin the interview by asking what role they need filled. "
            "If the user already mentioned the role in their first message, "
            "acknowledge it and start asking role-specific questions immediately."
        )
        return content

    def stream_response(self, messages):
        with self.client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=4096,
            system=self.system_prompt,
            messages=messages,
        ) as stream:
            full_text = ""
            for text in stream.text_stream:
                full_text += text
                yield text
            self._last_full_response = full_text

    def get_last_response_info(self):
        raw = getattr(self, "_last_full_response", "")
        is_complete = "[INTERVIEW_COMPLETE]" in raw
        display = raw.replace("[INTERVIEW_COMPLETE]", "").strip()
        return display, is_complete, raw
