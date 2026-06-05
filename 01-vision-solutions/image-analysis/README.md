# Lab 2A — Image Analysis (Azure Vision in Foundry Tools)

Single multi-feature call against **Image Analysis 4.0**: `CAPTION`, `TAGS`, `OBJECTS`, `READ` (OCR).
Auth is keyless via `DefaultAzureCredential` (Entra ID), matching the Week 1 setup.

## Run
```bash
python analyze_image.py                      # default sample image (URL)
python analyze_image.py --url https://...jpg # analyze an image by URL
python analyze_image.py --file ./photo.jpg   # analyze a local image
```
Requires `AZURE_AI_FOUNDRY_ENDPOINT` in the repo-root `.env` and `az login`.

## Exam notes (AI-102)
- **TAGS = what's in the image; OBJECTS = what + where (bounding boxes).** Don't confuse them.
- **READ (OCR)** handles printed *and* handwritten text — it's the answer for "extract text from an image/scan," not Document Intelligence (use that only when you need *structured fields*).
- **CAPTION / DENSE_CAPTIONS / SMART_CROPS / PEOPLE are region-gated** (e.g., East US, West US 2, West Europe). TAGS / OBJECTS / READ work in all Vision regions. The script falls back gracefully if CAPTION isn't supported.
- `gender_neutral_caption=True` is a **Responsible AI** control worth remembering.
