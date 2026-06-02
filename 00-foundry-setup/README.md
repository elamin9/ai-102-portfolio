# 00 — Foundry Setup

**Goal:** prove you can authenticate to a Microsoft Foundry resource from Python
and run one inference call against a deployed model. Once `test_connection.py`
prints `OK`, Week 1 is done.

## Prerequisites

1. Azure subscription with permission to create AI resources
2. Python 3.10+ and a virtual environment (`python -m venv .venv && source .venv/bin/activate`)
3. `pip install -r ../requirements.txt`

## Provision (one-time, in Azure Portal or via CLI)

1. Create a **Microsoft Foundry** resource (the umbrella — single endpoint + key).
   In the portal it may still show as "Azure AI Foundry" depending on rollout.
2. Inside it, create an **Azure AI Foundry project**.
3. In the project, deploy a model from **Foundry Models** (e.g., `gpt-4o-mini`).
   Note the **deployment name** — that's what you pass to the SDK, not the model name.
4. Copy from the project's **Connection details** pane:
   - Foundry endpoint (e.g., `https://<name>.services.ai.azure.com`)
   - Foundry key
   - Project connection string

## Configure

```bash
cp ../.env.example ../.env
# Edit ../.env and fill in the values from the previous step
```

## Run

```bash
python test_connection.py
```

Expected output:

```
[OK] Loaded env vars
[OK] Connected to Foundry endpoint: https://<your-resource>.services.ai.azure.com
[OK] Inference against deployment '<your-deployment>' returned:
     "Hello — connection verified."
```

If any step fails, the script prints which env var or call broke. Fix that one
thing, re-run.

## Microsoft Foundry mental model

```
Microsoft Foundry  (umbrella — single endpoint + key)
│
├── Foundry MODELS   ← generative AI catalog (Azure OpenAI lives here)
│   └── Deployments  ← a model instance you call (has a deployment_name)
│
└── Foundry TOOLS    ← prebuilt AI APIs (Vision, Face, Language, Speech, Translator)
```

For Week 1 we only need Foundry **Models**. Foundry **Tools** show up Week 2+.

## What this lab teaches (exam objectives touched)

- AI-102 §1: Plan and prepare to develop AI solutions on Azure
  - Authenticate to Azure AI services
  - Manage keys and endpoints
- AI-102 §3: Deploy and consume generative AI solutions
  - Connect to a deployed model in Azure AI Foundry
  - Send a chat completion request via the inference SDK
