from core.chat import Chat
from core.claude import Claude
from mcp_client import MCPClient


class CliChat(Chat):
    def __init__(
        self,
        clients: dict[str, MCPClient],
        claude_service: Claude,
    ):
        super().__init__(clients=clients, claude_service=claude_service)

    async def _process_query(self, query: str):
        prompt = f"""
        The user has a question:
        <query>
        {query}
        </query>
        """
        self.messages.append({"role": "user", "content": prompt})