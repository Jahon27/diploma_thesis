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
     None, None, None, None),
]


def diagram(source_name, preview_name):
    path = DIAGRAMS / f"{source_name}.drawio.xml"
    preview = PNGS / f"{preview_name}.png"
    image = None
    if preview.is_file():
        image = "data:image/png;base64," + base64.b64encode(preview.read_bytes()).decode()
    return {"filename": path.name, "xml": path.read_text(encoding="utf-8"), "image": image}


def variant(label, path, reference):
    code = path.read_text(encoding="utf-8")
    score = None
    try:
        ast.parse(code)
        syntax = True
    except SyntaxError:
        syntax = False
    if reference:
        result = evaluate(SOURCE / "reference" / reference, path)
        score = result["uml_fidelity"]["overall_uml_fidelity"]
    return {"label": label, "filename": path.name, "code": code,
            "score": score, "syntax": syntax}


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
        cases.append({"name": name, "diagrams": [diagram(class_name, class_name), diagram(sequence, sequence)],
                      "variants": variants})
    template = (Path(__file__).parent / "template.html").read_text(encoding="utf-8")
    payload = json.dumps(cases).replace("<", "\\u003c")
    (PROJECT / "demo.html").write_text(template.replace("__CASES__", payload), encoding="utf-8")
    print(f"Built {len(cases)} scenarios with {sum(len(case['variants']) for case in cases)} Python outputs.")


if __name__ == "__main__":
    build()
