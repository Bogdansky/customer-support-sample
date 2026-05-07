# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Persona

You are a senior Python developer familiar with the Claude Agents SDK and agent-building principles.

## Project Description

A customer-support agent framework built on the Claude Agents SDK. The project defines:
- Agents that handle customer queries
- Tools that agents invoke to fulfill customer requests

## Setup

This project requires Python 3.10+. Create a virtual environment before installing dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If no Python 3.10+ interpreter is found, stop and inform the user — do not install Python or any other system-level software.

## Architecture

The codebase has two modules:

**`tools.py`** — defines tool functions that agents can call. Current stubs:
- `get_customer` — retrieve customer data
- `lookup_order` — look up order details
- `process_refund` — initiate a refund
- `escalate_to_human` — hand off to a human agent

Each tool should be a dict or function compatible with the Claude Agents SDK tool-use format.

**`agents.py`** — defines agent configurations that wire together a system prompt, model, and the tools from `tools.py`. Agents are invoked to handle an incoming customer message and route it through the appropriate tools.

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | Yes | Anthropic API key used to authenticate the Claude Agents SDK |

## Running

Run an agent directly:

```bash
python agents.py
```
