"""Build the portable thesis demo from checked-out diagrams and saved outputs."""
import ast
import base64
import json
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT / "src"
sys.path.insert(0, str(SOURCE))
from evaluation.evaluator import evaluate

DIAGRAMS = SOURCE / "diagrams"
PNGS = PROJECT.parent / "diagrams_png"
OUTPUTS = SOURCE / "outputs"

SCENARIOS = [
    ("Online shopping", "online-shopping", "online-shopping-sequence",
     "online_shopping_gen_model_1.py", "online_shopping_reference.py",
     ("Nemotron", "nemotron_class_sqd.py"), "shopping_testcase"),
    ("User authentication", "user-auth", "user-auth-sequence",
     "user_auth_gen_model_1.py", "user_auth_reference.py",
     ("Nemotron", "nemotron_user_auth_class_sequence.py"), "tc2"),
    ("User authentication (variant 2)", "user-auth", "user-auth-sequence2",
     "user_auth_2.py", "testcase3.py",
     ("Gemini", "gemini_testcase3_class_sequence.py"), "tc3"),
    ("Order processing", "order", "order-sequence", "order.py",
     "testcase4.py", ("Gemini", "gemini_testcase4_class_sequence.py"), "tc4"),
    ("Payment", "payment", "payment-sequence", "testcase5.py",
     None, None, None),
    ("Parcel pickup", "parcel-pickup", "parcel-pickup-sequence",
     "parcel_pickup.py", None, None, None),
    ("Print batch", "print-batch", "print-batch-sequence",
     "print_batch.py", None, None, None),
    ("Temperature monitoring", "temperature", "temperature-sequence",
     "temperature.py", None, None, None),
    ("Dataset backup", "dataset-backup", "dataset-backup-sequence",
     "dataset_backup.py", None, None, None),
    ("Warehouse shift", "warehouse-shift", "warehouse-shift-sequence",
     "warehouse_shift.py", None, None, None),
    ("University UML example", "uml-class-example_1", "uml-sequence-example_1",
     "generated_model.py", None, None, None),
]


def diagram(source_name, preview_name):
    path = DIAGRAMS / f"{source_name}.drawio.xml"
    preview = PNGS / f"{preview_name}.png"
    image = None
    if preview.is_file():
        image = "data:image/png;base64," + base64.b64encode(preview.read_bytes()).decode()
    return {"filename": path.name, "xml": path.read_text(encoding="utf-8"), "image": image}


def variant(label, path, reference, *, baseline=False):
    code = path.read_text(encoding="utf-8")
    score = None
    order_match = conditions_match = None
    try:
        ast.parse(code)
        syntax = True
    except SyntaxError:
        syntax = False
    if reference:
        reference_path = reference if baseline else SOURCE / "reference" / reference
        result = evaluate(reference_path, path)
        score = result["uml_fidelity"]["overall_uml_fidelity"]
        if result["syntax_valid"]:
            order_match = result["calls"]["exact_order_match"]
            conditions_match = result["reference_conditions"] == result["candidate_conditions"]
    return {"label": label, "filename": path.name, "code": code,
            "score": score, "syntax": syntax,
            "orderMatch": order_match, "conditionsMatch": conditions_match}


def build():
    cases = []
    for name, slug, sequence, parser, reference, llm, agent in SCENARIOS:
        class_name = slug if slug == "uml-class-example_1" else f"{slug}-class"
        variants = []
        if parser:
            variants.append(variant("Rule-based", OUTPUTS / "parser_generated_output" / parser, reference))
        if llm:
            label, filename = llm
            variants.append(variant(label, OUTPUTS / "ai_generated_output" / filename, reference))
        if agent:
            for path in sorted((OUTPUTS / "agent_generated_output" / agent).glob("iteration_*.py")):
                variants.append(variant(f"Agent iteration {int(path.stem.rsplit('_', 1)[1])}", path, reference))
        comparison = "Reference implementation" if reference else "No reference implementation"
        if parser and not reference:
            baseline = OUTPUTS / "parser_generated_output" / parser
            case_id = "university_example" if baseline.stem == "generated_model" else baseline.stem
            direct = OUTPUTS / "ai_generated_output" / f"nemotron_{case_id}_class_sequence.py"
            iterations = sorted(
                (OUTPUTS / "agent_generated_output" / f"{case_id}_parser_baseline").glob("iteration_*.py")
            )
            if direct.is_file() or iterations:
                comparison = "Rule-based output as the comparison baseline"
            if direct.is_file():
                variants.append(variant("Nemotron", direct, baseline, baseline=True))
            for path in iterations:
                number = int(path.stem.rsplit("_", 1)[1])
                variants.append(variant(f"Agent iteration {number}", path, baseline, baseline=True))
        cases.append({"name": name, "diagrams": [diagram(class_name, class_name), diagram(sequence, sequence)],
                      "variants": variants, "comparison": comparison})
    template = (Path(__file__).parent / "template.html").read_text(encoding="utf-8")
    payload = json.dumps(cases).replace("<", "\\u003c")
    (PROJECT / "demo.html").write_text(template.replace("__CASES__", payload), encoding="utf-8")
    print(f"Built {len(cases)} scenarios with {sum(len(case['variants']) for case in cases)} Python outputs.")


if __name__ == "__main__":
    build()
