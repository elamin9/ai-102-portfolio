"""
Week 1 connection test — verifies the local environment can:
  1. Load Foundry credentials from .env
  2. Reach the Foundry endpoint
  3. Run one inference call against a deployed model in Foundry Models

Success looks like three [OK] lines. Any failure prints the specific check
that broke and exits non-zero.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(REPO_ROOT / ".env")


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}", file=sys.stderr)
    sys.exit(1)


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value or value.startswith("<"):
        fail(f"Missing env var: {name}. Copy .env.example to .env and fill it in.")
    return value


def main() -> None:
    endpoint = require_env("AZURE_AI_FOUNDRY_ENDPOINT")
    key = require_env("AZURE_AI_FOUNDRY_KEY")
    deployment = require_env("AZURE_OPENAI_DEPLOYMENT_NAME")
    print("[OK] Loaded env vars")

    try:
        from azure.ai.inference import ChatCompletionsClient
        from azure.ai.inference.models import SystemMessage, UserMessage
        from azure.core.credentials import AzureKeyCredential
    except ImportError as e:
        fail(
            f"Missing SDK: {e}. Run: pip install -r {REPO_ROOT / 'requirements.txt'}"
        )

    client = ChatCompletionsClient(
        endpoint=f"{endpoint.rstrip('/')}/openai/deployments/{deployment}",
        credential=AzureKeyCredential(key),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-08-01-preview"),
    )
    print(f"[OK] Connected to Foundry endpoint: {endpoint}")

    try:
        response = client.complete(
            messages=[
                SystemMessage(content="Reply with exactly: Hello — connection verified."),
                UserMessage(content="ping"),
            ],
            max_tokens=20,
            temperature=0.0,
        )
    except Exception as e:
        fail(f"Inference call failed: {type(e).__name__}: {e}")

    text = response.choices[0].message.content.strip()
    print(f"[OK] Inference against deployment '{deployment}' returned:")
    print(f'     "{text}"')


if __name__ == "__main__":
    main()
