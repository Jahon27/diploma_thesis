"""Run direct generation, agent repair, and evaluation for the parser-only cases."""
import argparse
import csv
import json
from pathlib import Path

from evaluation.evaluator import evaluate
from evaluation.run_evaluation import flatten_result

SOURCE = Path(__file__).resolve().parent
DIAGRAMS = SOURCE / "diagrams"
OUTPUTS = SOURCE / "outputs"
RESULTS = SOURCE / "evaluation" / "results"
CASES = ("dataset-backup", "parcel-pickup", "print-batch", "temperature", "warehouse-shift")
UNIVERSITY_CASE = "university-example"


def save_result(case, model, reference, candidate, run=1):
    result = evaluate(reference, candidate)
    # Include provenance in the detailed record and in the CSV model label.
    result["reference_kind"] = "rule_based_baseline"
    result["reference_file"] = reference.relative_to(SOURCE).as_posix()
    result["candidate_file"] = candidate.relative_to(SOURCE).as_posix()
    report = RESULTS / f"{case}_{model}_run_{run:02d}.json"
    report.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    csv_path = RESULTS / "evaluation_results.csv"
    with csv_path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        header = reader.fieldnames
        present = any((row["test_case"], row["model"], row["run"]) == (case, model, str(run)) for row in reader)
    if not present:
        with csv_path.open("a", encoding="utf-8", newline="") as stream:
            csv.DictWriter(stream, fieldnames=header).writerow(flatten_result(model, case, run, result))
    return result["uml_fidelity"]["overall_uml_fidelity"]


def run_case(case, stage, model):
    slug = case.replace("-", "_")
    class_xml = DIAGRAMS / f"{case}-class.drawio.xml"
    sequence_xml = DIAGRAMS / f"{case}-sequence.drawio.xml"
    reference = OUTPUTS / "parser_generated_output" / f"{slug}.py"
    if case == UNIVERSITY_CASE:
        class_xml = DIAGRAMS / "uml-class-example_1.drawio.xml"
        sequence_xml = DIAGRAMS / "uml-sequence-example_1.drawio.xml"
        reference = reference.with_name("generated_model.py")
    llm_output = OUTPUTS / "ai_generated_output" / f"nemotron_{slug}_class_sequence.py"
    agent_output = OUTPUTS / "agent_generated_output" / f"{slug}_parser_baseline"

    if stage in ("direct", "all"):
        from ai_experiments.openrouter_generator import generate_from_files

        if not llm_output.is_file() or not llm_output.stat().st_size:
            generate_from_files(class_xml, sequence_xml, llm_output, model=model)
        score = save_result(slug, "nemotron_vs_parser", reference, llm_output)
        print(f"{case}: direct LLM UML fidelity {score:.4f}", flush=True)
    if stage == "direct":
        return

    from agent.agent_runner import run_agent

    runs = [agent_output, *sorted(agent_output.parent.glob(f"{agent_output.name}_retry_*"))]
    last_run = runs[-1]
    run_number = len(runs)
    candidates = sorted(last_run.glob("iteration_*.py"))
    if len(candidates) >= 4 or (
        candidates and evaluate(reference, candidates[-1])["uml_fidelity"]["overall_uml_fidelity"] >= 1.0
    ):
        for candidate in candidates:
            save_result(slug, f"agent_{candidate.stem}_vs_parser", reference, candidate, run_number)
        return

    if candidates:
        run_number += 1
        last_run = agent_output.with_name(f"{agent_output.name}_retry_{run_number:02d}")

    try:
        run_agent(class_xml, sequence_xml, reference, last_run, max_iterations=3)
    finally:
        for candidate in sorted(last_run.glob("iteration_*.py")):
            score = save_result(slug, f"agent_{candidate.stem}_vs_parser", reference, candidate, run_number)
            print(f"{case}: {candidate.stem} UML fidelity {score:.4f}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=(*CASES, UNIVERSITY_CASE), help="Run only the specified case.")
    parser.add_argument("--stage", choices=("direct", "agent", "all"), default="all")
    parser.add_argument("--model", choices=("nvidia/nemotron-3-super-120b-a12b", "nvidia/nemotron-3-super-120b-a12b:free"),
                        default="nvidia/nemotron-3-super-120b-a12b:free")
    args = parser.parse_args()
    failures = []
    for case in (args.case,) if args.case else CASES:
        try:
            run_case(case, args.stage, args.model)
        except Exception as error:
            print(f"{case}: {type(error).__name__}: {error}", flush=True)
            failures.append(case)
    if failures:
        parser.exit(1, f"Incomplete scenarios: {', '.join(failures)}\n")


if __name__ == "__main__":
    main()
