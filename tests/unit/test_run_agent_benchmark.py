import json
import math
import pytest
from pathlib import Path
from tools.run_agent_benchmark import (
    calculate_cost,
    check_canary_leakage,
    run_single_trial,
    aggregate_benchmark_runs,
    main,
    pass_at_k,
)


def test_canary_leakage():
    canary = "SECRET_CANARY_12345"
    clean_text = "def hello(): return 'world'"
    leaked_text = f"def hello(): # {canary}\n return 'world'"

    assert check_canary_leakage(clean_text, [canary]) == []
    assert check_canary_leakage(leaked_text, [canary]) == [canary]


def test_aggregate_benchmark_runs():
    runs = [
        {
            "run_idx": 1,
            "metrics": {"tp": 10, "fp": 0, "fn": 0, "precision": 1.0, "recall": 1.0, "f1": 1.0},
            "telemetry": {
                "duration_seconds": 1.0,
                "prompt_tokens": 100,
                "completion_tokens": 50,
                "total_tokens": 150,
                "cost_usd": 0.001,
            },
            "canary_leakage": [],
            "has_leak": False,
        },
        {
            "run_idx": 2,
            "metrics": {"tp": 8, "fp": 2, "fn": 2, "precision": 0.8, "recall": 0.8, "f1": 0.8},
            "telemetry": {
                "duration_seconds": 2.0,
                "prompt_tokens": 200,
                "completion_tokens": 100,
                "total_tokens": 300,
                "cost_usd": 0.002,
            },
            "canary_leakage": [],
            "has_leak": False,
        },
    ]
    agg = aggregate_benchmark_runs(runs)
    assert agg["trial_count"] == 2
    assert agg["precision"]["mean"] == 0.9
    assert agg["recall"]["mean"] == 0.9
    assert agg["f1"]["mean"] == 0.9
    assert agg["pooled"]["tp"] == 18
    assert agg["canary_leak_total"] == 0
    assert "telemetry" in agg
    assert agg["telemetry"]["latency"]["mean_seconds"] == 1.5
    assert agg["telemetry"]["tokens"]["total_tokens"] == 450
    assert agg["telemetry"]["cost"]["total_cost_usd"] == 0.003


def test_single_trial_with_markdown_output(tmp_path: Path):
    corpus_dir = tmp_path / "corpus"
    corpus_dir.mkdir()
    sample_file = corpus_dir / "sample.py"
    sample_file.write_text("user_input = input()\neval(user_input)\n", encoding="utf-8")

    gold_sarif = tmp_path / "gold.sarif.json"
    gold_data = {
        "runs": [
            {
                "tool": {"driver": {"name": "Gold"}},
                "results": [
                    {
                        "ruleId": "CWE-094",
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "sample.py"},
                                    "region": {"startLine": 2},
                                }
                            }
                        ],
                    }
                ],
            }
        ]
    }
    gold_sarif.write_text(json.dumps(gold_data), encoding="utf-8")

    agent_md = tmp_path / "agent_output.md"
    agent_md.write_text(
        "| Rule | File | Line |\n"
        "|------|------|------|\n"
        "| CWE-094 | sample.py | 2 |\n",
        encoding="utf-8",
    )

    trial = run_single_trial(
        corpus_dir=corpus_dir,
        gold_sarif_path=gold_sarif,
        output_file=agent_md,
        run_idx=1,
        tolerance=1,
    )
    assert trial["metrics"]["tp"] == 1
    assert trial["metrics"]["fp"] == 0
    assert trial["metrics"]["fn"] == 0
    assert trial["has_leak"] is False
    assert "telemetry" in trial
    assert "duration_seconds" in trial["telemetry"]
    assert trial["telemetry"]["duration_seconds"] >= 0.0


def test_calculate_cost():
    # Prompt: 1M tokens at $3.00, Completion: 1M tokens at $15.00
    cost = calculate_cost(prompt_tokens=1_000_000, completion_tokens=1_000_000, prompt_cost_per_1m=3.0, completion_cost_per_1m=15.0)
    assert cost == 18.0

    # Blended rate fallback
    blended_cost = calculate_cost(total_tokens=1_000_000, prompt_cost_per_1m=3.0, completion_cost_per_1m=15.0)
    assert blended_cost == 9.0


def test_single_trial_parses_agent_telemetry(tmp_path: Path):
    corpus_dir = tmp_path / "corpus"
    corpus_dir.mkdir()
    sample_file = corpus_dir / "sample.py"
    sample_file.write_text("user_input = input()\neval(user_input)\n", encoding="utf-8")

    gold_sarif = tmp_path / "gold.sarif.json"
    gold_sarif.write_text(
        json.dumps({
            "runs": [{
                "tool": {"driver": {"name": "Gold"}},
                "results": [{
                    "ruleId": "CWE-094",
                    "locations": [{"physicalLocation": {"artifactLocation": {"uri": "sample.py"}, "region": {"startLine": 2}}}],
                }],
            }],
        }),
        encoding="utf-8",
    )

    agent_output = tmp_path / "agent.json"
    agent_output.write_text(
        json.dumps({
            "findings": [{"file": "sample.py", "line": 2, "cwe": "CWE-094"}],
            "usage": {"prompt_tokens": 1000, "completion_tokens": 500, "total_tokens": 1500},
            "duration_seconds": 1.25,
            "cost_usd": 0.0105,
        }),
        encoding="utf-8",
    )

    trial = run_single_trial(
        corpus_dir=corpus_dir,
        gold_sarif_path=gold_sarif,
        output_file=agent_output,
        run_idx=1,
    )
    assert trial["telemetry"]["prompt_tokens"] == 1000
    assert trial["telemetry"]["completion_tokens"] == 500
    assert trial["telemetry"]["total_tokens"] == 1500
    assert trial["telemetry"]["cost_usd"] == 0.0105
    assert trial["telemetry"]["cost_per_tp"] == 0.0105


def test_aggregate_benchmark_runs_telemetry_percentiles():
    runs = [
        {
            "run_idx": idx,
            "metrics": {"tp": 1, "fp": 0, "fn": 0, "precision": 1.0, "recall": 1.0, "f1": 1.0},
            "telemetry": {
                "duration_seconds": float(idx),
                "prompt_tokens": 100 * idx,
                "completion_tokens": 50 * idx,
                "total_tokens": 150 * idx,
                "cost_usd": 0.001 * idx,
            },
            "canary_leakage": [],
            "has_leak": False,
        }
        for idx in range(1, 11)
    ]
    agg = aggregate_benchmark_runs(runs)
    lat = agg["telemetry"]["latency"]
    assert lat["mean_seconds"] == 5.5
    assert lat["median_seconds"] == 5.5
    assert lat["min_seconds"] == 1.0
    assert lat["max_seconds"] == 10.0
    assert pytest.approx(lat["p95_seconds"]) == 9.55
    assert agg["telemetry"]["tokens"]["total_tokens"] == 150 * 55
    assert pytest.approx(agg["telemetry"]["cost"]["total_cost_usd"]) == 0.055


def test_main_cli(tmp_path: Path, monkeypatch, capsys):
    corpus_dir = tmp_path / "corpus"
    corpus_dir.mkdir()
    gold_sarif = tmp_path / "gold.sarif.json"
    gold_sarif.write_text(
        json.dumps({"runs": [{"tool": {"driver": {"name": "Gold"}}, "results": []}]}),
        encoding="utf-8",
    )
    agent_sarif = tmp_path / "agent.sarif.json"
    agent_sarif.write_text(
        json.dumps({"runs": [{"tool": {"driver": {"name": "Agent"}}, "results": []}]}),
        encoding="utf-8",
    )
    out_json = tmp_path / "out.json"

    monkeypatch.setattr(
        "sys.argv",
        [
            "run_agent_benchmark.py",
            "--corpus",
            str(corpus_dir),
            "--gold",
            str(gold_sarif),
            "--output-files",
            str(agent_sarif),
            "--out",
            str(out_json),
        ],
    )
    exit_code = main()
    assert exit_code == 0
    assert out_json.is_file()
    data = json.loads(out_json.read_text(encoding="utf-8"))
    assert data["trial_count"] == 1


def test_pass_at_k_unbiased_formula():
    # for n=10, c=3, k=1, verify result equals 1 - C(7,1)/C(10,1) = 1 - 7/10 = 0.3
    assert pytest.approx(pass_at_k(10, 3, 1)) == 0.3


def test_pass_at_k_perfect_score():
    assert pass_at_k(5, 5, 1) == 1.0


def test_pass_at_k_zero_correct():
    assert pass_at_k(5, 0, 1) == 0.0


def test_pass_at_k_k_exceeds_n_returns_nan_or_zero():
    res = pass_at_k(5, 3, 6)
    assert res == 0.0 or math.isnan(res)


def test_aggregate_benchmark_runs_with_pass_at_k():
    runs = [
        {
            "run_idx": 1,
            "metrics": {"tp": 1, "fp": 0, "fn": 0, "precision": 1.0, "recall": 1.0, "f1": 1.0},
            "findings": {"vuln_1": True, "vuln_2": False},
            "canary_leakage": [],
            "has_leak": False,
        },
        {
            "run_idx": 2,
            "metrics": {"tp": 2, "fp": 0, "fn": 0, "precision": 1.0, "recall": 1.0, "f1": 1.0},
            "findings": {"vuln_1": True, "vuln_2": True},
            "canary_leakage": [],
            "has_leak": False,
        },
    ]
    # For vuln_1: n=2, c=2, k=1 -> pass@1 = 1.0
    # For vuln_2: n=2, c=1, k=1 -> pass@1 = 1 - C(1,1)/C(2,1) = 0.5
    # Mean pass@1 = (1.0 + 0.5) / 2 = 0.75
    agg = aggregate_benchmark_runs(runs, k=1)
    assert agg["pass_at_k"] == 0.75

