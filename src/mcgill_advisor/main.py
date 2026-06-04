from __future__ import annotations

import argparse
import asyncio
import json
import os

from dotenv import load_dotenv
from agents import Runner

from mcgill_advisor.agent import build_agent
from mcgill_advisor.schemas import AdvisingRecommendation


async def run_advisor(question: str, model: str | None = None) -> AdvisingRecommendation:
    agent = build_agent(model=model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))
    result = await Runner.run(agent, question, max_turns=6)
    return result.final_output_as(AdvisingRecommendation)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the McGill course advisor agent.")
    parser.add_argument("question", nargs="*", help="Advising question to ask the agent.")
    parser.add_argument("--model", help="OpenAI model to use. Defaults to OPENAI_MODEL or gpt-4.1-mini.")
    parser.add_argument("--timeout", type=int, default=90, help="Maximum seconds to wait for one agent run.")
    parser.add_argument("--json", action="store_true", help="Print raw structured JSON.")
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()
    question = " ".join(args.question).strip()

    if not question:
        question = input("Advising question: ").strip()

    recommendation = asyncio.run(asyncio.wait_for(run_advisor(question, model=args.model), timeout=args.timeout))

    if args.json:
        print(recommendation.model_dump_json(indent=2))
        return

    print("\nSummary")
    print(recommendation.summary)
    print("\nRecommendations")
    for item in recommendation.recommendations:
        missing = f" Missing prerequisites: {', '.join(item.missing_prerequisites)}." if item.missing_prerequisites else ""
        print(f"- {item.course_code}: {item.decision} ({item.risk_level}). {item.reason}{missing}")
    print(f"\nTotal credits: {recommendation.total_credits}")
    print(f"Requires advisor approval: {recommendation.requires_advisor_approval}")
    if recommendation.approval_reason:
        print(f"Approval reason: {recommendation.approval_reason}")
    if recommendation.risks:
        print("\nRisks")
        for risk in recommendation.risks:
            print(f"- {risk}")
    if recommendation.next_steps:
        print("\nNext steps")
        for step in recommendation.next_steps:
            print(f"- {step}")


if __name__ == "__main__":
    main()
