"""
Lab 2A — Azure Vision in Foundry Tools: Image Analysis 4.0
Demonstrates a single multi-feature call: CAPTION, TAGS, OBJECTS, READ (OCR).

Auth: keyless (DefaultAzureCredential / Entra ID) — same pattern as Week 1.
Key-based auth is disabled on this subscription by policy.

Usage:
    python analyze_image.py                         # uses the default sample URL
    python analyze_image.py --url https://...jpg    # analyze an image by URL
    python analyze_image.py --file ./photo.jpg      # analyze a local image

Exam note: CAPTION / DENSE_CAPTIONS / SMART_CROPS / PEOPLE are only available
in select regions (e.g., East US, West US 2, West Europe). TAGS / OBJECTS / READ
work in all Vision regions. If CAPTION errors, your Foundry resource's region
doesn't support it — the script falls back to the region-agnostic features.
"""
import os
import argparse
from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.identity import DefaultAzureCredential
from azure.core.exceptions import HttpResponseError

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", "..", ".env"))

ENDPOINT = os.getenv("AZURE_AI_FOUNDRY_ENDPOINT")
DEFAULT_URL = "https://learn.microsoft.com/azure/ai-services/computer-vision/media/quickstarts/presentation.png"

# Region-agnostic features always work; CAPTION is region-gated.
REGION_AGNOSTIC = [VisualFeatures.TAGS, VisualFeatures.OBJECTS, VisualFeatures.READ]
ALL_FEATURES = [VisualFeatures.CAPTION] + REGION_AGNOSTIC


def get_client() -> ImageAnalysisClient:
    if not ENDPOINT:
        raise SystemExit("❌ Missing AZURE_AI_FOUNDRY_ENDPOINT in .env")
    return ImageAnalysisClient(endpoint=ENDPOINT, credential=DefaultAzureCredential())


def analyze(client: ImageAnalysisClient, *, url: str | None, file: str | None):
    """Call Image Analysis, retrying without CAPTION if the region rejects it."""
    kwargs = dict(visual_features=ALL_FEATURES, gender_neutral_caption=True)
    source = {"image_url": url} if url else {"image_data": open(file, "rb").read()}
    try:
        return client.analyze(**source, **kwargs) if file else client.analyze_from_url(url, **kwargs)
    except HttpResponseError as e:
        if "feature" in str(e).lower() or "region" in str(e).lower():
            print("⚠️  CAPTION not supported in this region — retrying without it.\n")
            kwargs["visual_features"] = REGION_AGNOSTIC
            return client.analyze(**source, **kwargs) if file else client.analyze_from_url(url, **kwargs)
        raise


def print_results(result):
    print("=" * 60)
    print(f"Image size: {result.metadata.width} x {result.metadata.height}")
    print(f"Model version: {result.model_version}")
    print("=" * 60)

    # CAPTION — one sentence describing the whole image
    if result.caption is not None:
        print(f"\n📝 CAPTION: \"{result.caption.text}\"  ({result.caption.confidence:.1%})")

    # TAGS — content labels with confidence
    if result.tags is not None:
        print("\n🏷️  TAGS:")
        for tag in result.tags.list:
            print(f"   - {tag.name:<20} {tag.confidence:.1%}")

    # OBJECTS — detected objects WITH bounding boxes (x, y, w, h)
    if result.objects is not None:
        print("\n📦 OBJECTS (with bounding boxes):")
        for obj in result.objects.list:
            b = obj.bounding_box
            label = obj.tags[0]
            print(f"   - {label.name:<20} {label.confidence:.1%}  "
                  f"box=[x={b.x}, y={b.y}, w={b.width}, h={b.height}]")

    # READ — OCR text (printed + handwritten), line by line
    if result.read is not None:
        print("\n🔤 OCR TEXT (Read):")
        lines = [line.text for block in result.read.blocks for line in block.lines]
        if lines:
            for line in lines:
                print(f"   {line}")
        else:
            print("   (no text detected)")

    print("\n✅ Image analysis complete.")


def main():
    parser = argparse.ArgumentParser(description="Lab 2A — Azure Vision Image Analysis")
    g = parser.add_mutually_exclusive_group()
    g.add_argument("--url", help="Image URL to analyze")
    g.add_argument("--file", help="Local image path to analyze")
    args = parser.parse_args()

    url = args.url if (args.url or args.file) else DEFAULT_URL
    if args.file:
        url = None

    client = get_client()
    result = analyze(client, url=url, file=args.file)
    print_results(result)


if __name__ == "__main__":
    main()
