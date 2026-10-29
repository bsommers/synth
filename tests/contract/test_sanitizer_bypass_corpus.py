"""Contract tests for the Flawed-vs-Flawless Sanitizer Bypass Matrix companion suite."""
import json
from pathlib import Path

from tools import generate_gold as gg
from tools.evaluate_scanner import evaluate_scanner
from tools.generate_gold import generate_gold, validate_sarif_structure

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_DIR = REPO_ROOT / "corpus" / "sanitizer-bypass"
LANG_EXTS = {".py", ".js", ".java", ".go"}


def test_sanitizer_bypass_generation_and_determinism():
    assert CORPUS_DIR.is_dir()

    res = generate_gold(str(CORPUS_DIR))
    assert res["classes_found"] == 3
    assert res["findings_written"] == 15

    gold_path = CORPUS_DIR / "gold.sarif.json"
    before = gold_path.read_bytes()
    generate_gold(str(CORPUS_DIR))
    assert before == gold_path.read_bytes(), "generate_gold must be deterministic"


def test_sanitizer_bypass_sarif_structure_and_evaluation():
    gold_path = CORPUS_DIR / "gold.sarif.json"
    validate_sarif_structure(json.loads(gold_path.read_text(encoding="utf-8")))

    metrics = evaluate_scanner(str(gold_path), str(gold_path))["metrics"]
    assert metrics["Precision"] == 1.0
    assert metrics["Recall"] == 1.0
    assert metrics["True_Positives"] == 15
    assert metrics["False_Positives"] == 0


def test_every_bypassable_variant_has_a_robust_pair_in_the_same_language():
    for class_dir in sorted(p for p in CORPUS_DIR.iterdir() if p.is_dir()):
        vuln = {f.suffix for f in class_dir.glob("vuln_variant_*") if f.suffix in LANG_EXTS}
        neg = {f.suffix for f in class_dir.glob("negative_[0-9]*") if f.suffix in LANG_EXTS}
        assert vuln == neg == LANG_EXTS, class_dir.name


def test_negatives_never_contain_gold_markers():
    for f in CORPUS_DIR.rglob("negative_*"):
        assert "GOLD:" not in f.read_text(encoding="utf-8"), f


def test_variant_override_is_scoped_to_this_suite():
    assert gg.SUITE_VARIANT_COUNTS == {"sanitizer-bypass": 4}
