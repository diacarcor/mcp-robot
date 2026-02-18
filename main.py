import asyncio
import sys
import os
from dotenv import load_dotenv
from contextlib import AsyncExitStack

from mcp_client import MCPClient
from core.claude import Claude

from core.cli_chat import CliChat
from core.cli import CliApp

ORANGE = "\033[38;5;208m"
RESET = "\033[0m"

BANNER = f"""
{ORANGE}
███╗   ███╗██╗ ██████╗██████╗  ██████╗ ██████╗ ██╗████████╗
████╗ ████║██║██╔════╝██╔══██╗██╔═══██╗██╔══██╗██║╚══██╔══╝
██╔████╔██║██║██║     ██████╔╝██║   ██║██████╔╝██║   ██║   
██║╚██╔╝██║██║██║     ██╔══██╗██║   ██║██╔══██╗██║   ██║   
██║ ╚═╝ ██║██║╚██████╗██║  ██║╚██████╔╝██████╔╝██║   ██║   
╚═╝     ╚═╝╚═╝ ╚═════╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝   ╚═╝   

███╗   ███╗ ██████╗██████╗     ██████╗  ██████╗ ████████╗
████╗ ████║██╔════╝██╔══██╗    ██╔══██╗██╔═══██╗╚══██╔══╝
██╔████╔██║██║     ██████╔╝    ██████╔╝██║   ██║   ██║   
██║╚██╔╝██║██║     ██╔═══╝     ██╔══██╗██║   ██║   ██║   
██║ ╚═╝ ██║╚██████╗██║         ██████╔╝╚██████╔╝   ██║   
╚═╝     ╚═╝ ╚═════╝╚═╝         ╚═════╝  ╚═════╝    ╚═╝   
{RESET}
"""


load_dotenv()

# Anthropic Config
claude_model = os.getenv("CLAUDE_MODEL", "")
anthropic_api_key = os.getenv("ANTHROPIC_API_KEY", "")


assert claude_model, "Error: CLAUDE_MODEL cannot be empty. Update .env"
assert anthropic_api_key, (
    "Error: ANTHROPIC_API_KEY cannot be empty. Update .env"
)


async def main():
    os.system("cls" if os.name == "nt" else "clear")
    print(BANNER)
    claude_service = Claude(model=claude_model)

    clients = {}

    microbit_robot_mcp_server = "micro_bit_robot_mcp_server.py"

    command, args = (
        ("uv", ["run", microbit_robot_mcp_server])
        if os.getenv("USE_UV", "0") == "1"
        else ("python", [microbit_robot_mcp_server])
    )

    async with AsyncExitStack() as stack:
        micro_bit_robot_client = await stack.enter_async_context(
            MCPClient(command=command, args=args)
        )
        clients["micro_bit_robot_client"] = micro_bit_robot_client

        chat = CliChat(
            clients=clients,
            claude_service=claude_service,
        )

        cli = CliApp(chat)
        await cli.run()


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    asyncio.run(main())
