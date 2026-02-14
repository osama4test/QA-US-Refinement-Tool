import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from app.devops_client import fetch_work_item
from app.ai_analyzer import analyze_story


# 🔥 Explicitly load .env from project root (fixes -m issue)
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BASE_DIR / ".env")


def main():
    openai_key = os.getenv("OPENAI_API_KEY")
    devops_pat = os.getenv("AZURE_DEVOPS_PAT")

    # --- Validate Environment Variables ---
    if not openai_key:
        print("❌ OPENAI_API_KEY not set in .env")
        sys.exit(1)

    if not devops_pat:
        print("❌ AZURE_DEVOPS_PAT not set in .env")
        sys.exit(1)

    # --- Get DevOps URL ---
    url = input("Enter Azure DevOps work item URL:\n").strip()

    if not url.startswith("https://dev.azure.com"):
        print("❌ Invalid Azure DevOps URL.")
        sys.exit(1)

    # --- Fetch Story ---
    try:
        print("\n🔄 Fetching story from Azure DevOps...")
        story = fetch_work_item(url, devops_pat)
    except Exception as e:
        print(f"❌ Failed to fetch work item:\n{e}")
        sys.exit(1)

    # --- Analyze Story ---
    try:
        print("🤖 Analyzing story with AI...")
        result = analyze_story(story, openai_key)
    except Exception as e:
        print(f"❌ AI analysis failed:\n{e}")
        sys.exit(1)

    # --- Print Results ---
    print("\n==============================")
    print("📌 REFINEMENT ANALYSIS RESULT")
    print("==============================")

    gaps = result.get("missing_acceptance_criteria", [])
    questions = result.get("questions_for_product_owner", [])

    print("\n=== Gaps Identified ===")
    if gaps:
        for g in gaps:
            print(f"- {g}")
    else:
        print("- No major gaps detected.")

    print("\n=== Questions to Ask PO ===")
    if questions:
        for q in questions:
            print(f"- {q}")
    else:
        print("- No clarification questions generated.")

    print("\n✅ Analysis Complete.\n")


if __name__ == "__main__":
    main()
