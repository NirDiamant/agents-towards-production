"""Deploy and operate a web app on Floo through its remote MCP server.

Floo's MCP server is hosted, so there is no local server to run: this script
connects over Streamable HTTP to https://api.getfloo.com/mcp and authenticates
with the FLOO_KEY environment variable as a Bearer token.

Run:
    pip install -r requirements.txt
    export FLOO_KEY="your_floo_api_key_here"
    python app.py
"""

import asyncio
import os

from mcp import ClientSession

try:  # mcp >= 1.8 renamed the helper; support both spellings.
    from mcp.client.streamable_http import streamablehttp_client as http_client
except ImportError:  # pragma: no cover
    from mcp.client.streamable_http import streamable_http_client as http_client

FLOO_MCP_URL = "https://api.getfloo.com/mcp"


async def main() -> None:
    floo_key = os.environ["FLOO_KEY"]

    # The Authorization header is sent on every request to the remote server.
    headers = {"Authorization": f"Bearer {floo_key}"}

    async with http_client(FLOO_MCP_URL, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. Discover what the server offers before calling anything.
            tools = await session.list_tools()
            print("Floo tools:", sorted(t.name for t in tools.tools))

            # 2. Read-only calls first: see the account this key can act on.
            orgs = await session.call_tool("list_orgs", {})
            print("Organizations:", orgs.content)

            apps = await session.call_tool("list_apps", {})
            print("Apps:", apps.content)

            # 3. The write path an agent uses to ship (left commented so a
            #    first run is read-only; uncomment once the org looks right):
            #
            # app = await session.call_tool(
            #     "create_app", {"name": "my-agent-app"}
            # )
            # plan = await session.call_tool(
            #     "plan_deploy", {"app_id": "<app id from create_app>"}
            # )
            # logs = await session.call_tool(
            #     "get_logs", {"app_id": "<app id from create_app>"}
            # )


if __name__ == "__main__":
    asyncio.run(main())
