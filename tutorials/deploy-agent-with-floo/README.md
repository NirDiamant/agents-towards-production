![](https://europe-west1-atp-views-tracker.cloudfunctions.net/working-analytics?notebook=tutorials--deploy-agent-with-floo--README)

# Deploy and Operate an Agent-Built App with Floo over MCP 🚀

## Overview

Most agent tutorials stop at a working prototype on localhost. This tutorial covers the last mile: handing the app to a production platform through the same protocol the agent already speaks, the Model Context Protocol (MCP).

[Floo](https://getfloo.com/?utm_source=agents-towards-production&utm_medium=github&utm_campaign=tutorial) runs agents' web apps in production: hosting, Postgres, sign-in for people and agents, scheduled jobs, file storage, secrets, and logs. Its MCP server is remote and hosted, so there is nothing to install or run locally: an MCP client connects to `https://api.getfloo.com/mcp` over Streamable HTTP, authenticates with a Floo API key, and can then create apps, plan deploys, set environment variables, and read logs through tools such as `list_orgs`, `list_apps`, `create_app`, `plan_deploy`, `list_deploys`, `get_logs`, and `set_env_var`.

## Sign Up for Floo

1. Sign up for Floo and create an organization.
2. Create an API key for that organization.
3. Export it before running the notebook or the script:

```bash
export FLOO_KEY="your_floo_api_key_here"
```

## What You'll Learn

- **Remote MCP servers**: Connect an MCP client to a hosted server over Streamable HTTP instead of spawning a local stdio server, as in the [agent-with-mcp](../agent-with-mcp/) tutorial.
- **Bearer authentication for MCP**: Send the `FLOO_KEY` API key as an `Authorization: Bearer` header on the MCP connection.
- **Tool discovery before action**: List the tools the server exposes and inspect your organizations and apps before changing anything.
- **Deploy and operate loop**: Create an app, plan a deploy, and read deploy logs back through MCP tools, the same loop an agent runs in production.

## Tutorial

### **[deploy_agent_with_floo.ipynb](./deploy_agent_with_floo.ipynb)**

The notebook walks through connecting to the Floo MCP server, discovering its tools, listing organizations and apps, and running the create, deploy, and logs flow. The same flow is available as a plain script in [`app.py`](./app.py) for use outside Jupyter.

## Quick Start

```bash
pip install -r requirements.txt
export FLOO_KEY="your_floo_api_key_here"
python app.py
```

## How It Works

```mermaid
flowchart LR
    A[Your agent / this notebook] -->|Streamable HTTP + Bearer FLOO_KEY| B[Floo MCP server<br/>api.getfloo.com/mcp]
    B --> C[create_app / plan_deploy]
    B --> D[list_apps / list_deploys / get_logs]
    B --> E[set_env_var]
    C --> F[(Production app:<br/>hosting, Postgres, auth, jobs, storage)]
```

## Additional Considerations

- Treat `FLOO_KEY` like any production credential: keep it in an environment variable or secret store, never in the notebook.
- Start read-only (`list_orgs`, `list_apps`, `list_tools`) against a real account before calling tools that create or deploy apps.
- Floo also supports OAuth for the MCP server; the API key flow in this tutorial is the simplest path for scripts and notebooks.
