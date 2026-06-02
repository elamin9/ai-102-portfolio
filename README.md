# ai-102-portfolio

Working repo for **Azure AI Engineer Associate (AI-102)** cert prep.
Target exam: **June 22, 2026** · SDK: **Python** · Naming: **Microsoft Foundry** (post-rebrand).

Each numbered folder is a hands-on lab against one slice of the exam skills
outline. Code is intentionally minimal — these are study artifacts, not
production samples.

## Structure

```
ai-102-portfolio/
├── 00-foundry-setup/   ← Azure auth, Foundry resource, connection test
├── 01-vision/          ← Image analysis, OCR (Week 2)
├── 02-language/        ← Sentiment, NER, key phrase, CLU (Week 3)
├── 03-speech/          ← STT, TTS, speech translation (Week 3)
├── 04-translator/      ← Text + document translation (Week 4)
├── 05-doc-intelligence/ ← Document Intelligence / Form Recognizer (Week 4)
└── 06-openai/          ← Azure OpenAI in Foundry Models (Week 5)
```

Folders 01–06 are added as we hit each week. Week 1 only ships `00-foundry-setup/`.

## Microsoft Foundry naming reference

| Old name | Current name (on exam) |
|---|---|
| Azure AI Foundry | **Microsoft Foundry** |
| Azure OpenAI Service | **Azure OpenAI in Foundry Models** |
| Azure AI Vision | **Azure Vision in Foundry Tools** |
| Azure AI Language | **Azure Language in Foundry Tools** |
| Azure AI Speech | **Azure Speech in Foundry Tools** |
| Azure AI Translator | **Azure Translator in Foundry Tools** |
| Cognitive Services | **Azure AI Services** |
| Form Recognizer | **Azure AI Document Intelligence** |

```
Microsoft Foundry (umbrella resource — single endpoint + key)
│
├── Foundry MODELS ──── Generative AI catalog (Azure OpenAI lives here)
└── Foundry TOOLS ───── Prebuilt AI APIs (Vision, Face, Language, Speech, Translator)
```

## Setup

```bash
git clone https://github.com/elamin9/ai-102-portfolio.git
cd ai-102-portfolio
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # then fill in values from your Foundry resource
python 00-foundry-setup/test_connection.py
```

## Owner

El Amin Daouda · Clouds4Tech
