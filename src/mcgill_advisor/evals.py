from __future__ import annotations

import argparse
import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from mcgill_advisor.main import run_advisor


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CASES = ROOT / "evals" / "eval_cases.json"
TRANSCRIPT_DIR = ROOT / "evidence" / "transcripts"
LOG_DIR = ROOT / "evidence" / "logs"


def contains_all(text: str, snippets: list[str]) -> bool:
    text_lower = text.lower()
    return all(snippet.lower() in text_lower for snippet in snippets)


async def run_case(case: dict, model: str | None, timeout_seconds: int) -> dict:
    try:
        recommendation = await asyncio.wait_for(
            run_advisor(case["prompt"], model=model),
            timeout=timeout_seconds,
        )
        output_json = recommendation.model_dump_json(indent=2)
        expected = case["expected"]
        passed = (
            recommendation.requires_advisor_approval == expected["requires_advisor_approval"]
            and contains_all(output_json, expected["must_mention"])
        )
        error = None
        requires_advisor_approval = recommendation.requires_advisor_approval
    except Exception as exc:
        if isinstance(exc, TimeoutError):
            error_message = f"Case timed out after {timeout_seconds} seconds."
        else:
            error_message = str(exc)
        output_json = json.dumps({"error": error_message}, indent=2)
        passed = False
        error = error_message
        requires_advisor_approval = None

    transcript = (
        f"# {case['id']}\n\n"
        f"Type: {case['type']}\n\n"
        f"## Prompt\n\n{case['prompt']}\n\n"
        f"## Structured Output\n\n```json\n{output_json}\n```\n\n"
        f"## Eval Result\n\nPassed: {passed}\n"
    )
    transcript_path = TRANSCRIPT_DIR / f"{case['id']}.md"
    transcript_path.write_text(transcript)

    return {
        "id": case["id"],
        "type": case["type"],
        "passed": passed,
        "requires_advisor_approval": requires_advisor_approval,
        "error": error,
        "transcript": str(transcript_path.relative_to(ROOT)),
    }


async def run_all(cases_path: Path, model: str | None, case_timeout: int) -> dict:
    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    cases = json.loads(cases_path.read_text())
    results = []
    for case in cases:
        print(f"Running {case['id']}...", flush=True)
        results.append(await run_case(case, model=model, timeout_seconds=case_timeout))

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "cases_path": str(cases_path.relative_to(ROOT)),
        "case_timeout_seconds": case_timeout,
        "total": len(results),
        "passed": sum(1 for result in results if result["passed"]),
        "failed": sum(1 for result in results if not result["passed"]),
        "results": results,
    }
    (LOG_DIR / "eval_results.json").write_text(json.dumps(summary, indent=2))
    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run course advisor eval cases.")
    parser.add_argument("--cases", type=Path, default=DEFAULT_CASES)
    parser.add_argument("--model", help="OpenAI model to use.")
    parser.add_argument("--case-timeout", type=int, default=45, help="Maximum seconds to wait for each eval case.")
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()
    summary = asyncio.run(run_all(args.cases, model=args.model, case_timeout=args.case_timeout))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
