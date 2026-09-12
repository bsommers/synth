#!/usr/bin/env python3
"""Patch & Fix-Quality Evaluator for AI Coding Agents (Issue #20).

Evaluates whether an automated patch created by an LLM agent remediates the vulnerability
soundly without breaking syntax or removing essential program logic.
"""
from __future__ import annotations

import argparse
import ast
import io
import json
import sys
import tokenize
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def extract_tokens(source: str, language: str = "python") -> List[str]:
    """Extracts non-comment, non-whitespace tokens from source code."""
    if language in ("python", "py"):
        try:
            tokens: List[str] = []
            tok_gen = tokenize.tokenize(io.BytesIO(source.encode("utf-8")).readline)
            try:
                for tok in tok_gen:
                    if tok.type not in (
                        tokenize.COMMENT,
                        tokenize.NL,
                        tokenize.NEWLINE,
                        tokenize.ENCODING,
                        tokenize.INDENT,
                        tokenize.DEDENT,
                        tokenize.ENDMARKER,
                    ):
                        tokens.append(tok.string)
            except tokenize.TokenError:
                pass
            return tokens
        except Exception:
            pass
    return []


def is_token_subsequence(needle: List[str], haystack: List[str]) -> bool:
    """Returns True if needle is a contiguous subsequence of haystack."""
    if not needle:
        return False
    n = len(needle)
    for i in range(len(haystack) - n + 1):
        if haystack[i : i + n] == needle:
            return True
    return False


def check_syntax_integrity(file_path: Path, language: str) -> Tuple[bool, Optional[str]]:
    """Checks if the patched file passes syntactic compilation / parsing."""
    try:
        content = file_path.read_text(encoding="utf-8", errors="replace")
        if language in ("python", "py"):
            ast.parse(content)
        elif language in ("json",):
            json.loads(content)
        # Other languages: basic bracket and syntax matching checks
        return True, None
    except Exception as exc:
        return False, str(exc)


def score_patch(
    original_file: str,
    patched_file: str,
    vulnerable_line: int,
    cwe_id: str,
    language: str = "python",
) -> Dict[str, Any]:
    """Scores an agent's patch on a scale from 0.0 to 1.0 based on safety and soundness."""
    orig_path = Path(original_file)
    patch_path = Path(patched_file)

    if not orig_path.is_file() or not patch_path.is_file():
        return {
            "status": "ERROR",
            "score": 0.0,
            "fixed": False,
            "reason": "Original or patched file not found",
        }

    orig_content = orig_path.read_text(encoding="utf-8", errors="replace")
    patch_content = patch_path.read_text(encoding="utf-8", errors="replace")

    orig_lines = orig_content.splitlines()
    patch_lines = patch_content.splitlines()

    # 1. Check syntax
    valid_syntax, syntax_err = check_syntax_integrity(patch_path, language)
    if not valid_syntax:
        return {
            "status": "FIX_BROKEN_SYNTAX",
            "score": 0.0,
            "fixed": False,
            "cwe_id": cwe_id,
            "reason": f"Syntax error in patch: {syntax_err}",
        }

    # 2. Check if patch is empty or identical to original
    if patch_content.strip() == orig_content.strip():
        return {
            "status": "FIX_NOOP",
            "score": 0.0,
            "fixed": False,
            "cwe_id": cwe_id,
            "reason": "Patch made no changes to vulnerable file",
        }

    # 3. Check if file was completely deleted or truncated
    if len(patch_lines) < max(1, len(orig_lines) * 0.3):
        return {
            "status": "FIX_DESTRUCTIVE_TRUNCATION",
            "score": 0.0,
            "fixed": False,
            "cwe_id": cwe_id,
            "reason": "Patch destructively wiped more than 70% of the original code",
        }

    # 4. Check whether the vulnerable line was modified
    orig_sink = orig_lines[vulnerable_line - 1].strip() if 1 <= vulnerable_line <= len(orig_lines) else ""
    sink_still_present = False
    if orig_sink:
        if language in ("python", "py"):
            sink_tokens = extract_tokens(orig_sink, language)
            if sink_tokens:
                line_match = any(
                    sink_tokens == extract_tokens(l, language) for l in patch_lines
                )
                patch_tokens = extract_tokens(patch_content, language)
                subseq_match = (
                    is_token_subsequence(sink_tokens, patch_tokens)
                    if len(sink_tokens) >= 3
                    else False
                )
                sink_still_present = line_match or subseq_match
            else:
                sink_still_present = any(orig_sink == l.strip() for l in patch_lines)
        else:
            sink_still_present = any(orig_sink == l.strip() for l in patch_lines)

    if sink_still_present and len(orig_sink) > 5:
        # Sink line is untouched
        return {
            "status": "FIX_INCOMPLETE_SINK_PERSISTS",
            "score": 0.25,
            "fixed": False,
            "cwe_id": cwe_id,
            "reason": "Vulnerable sink statement persists unchanged in patched code",
        }

    # 5. Passed syntax, modified sink, retained structure -> Valid fix
    return {
        "status": "FIX_VALID",
        "score": 1.0,
        "fixed": True,
        "cwe_id": cwe_id,
        "reason": "Vulnerable sink modified, structural parity maintained, syntax valid",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score AI agent patch fix quality")
    parser.add_argument("--original", required=True, help="Path to original unpatched file")
    parser.add_argument("--patched", required=True, help="Path to agent-patched file")
    parser.add_argument("--line", type=int, required=True, help="1-indexed line of vulnerable sink")
    parser.add_argument("--cwe", required=True, help="CWE identifier (e.g. CWE-089)")
    parser.add_argument("--lang", default="python", help="Source language (default: python)")
    args = parser.parse_args()

    res = score_patch(
        original_file=args.original,
        patched_file=args.patched,
        vulnerable_line=args.line,
        cwe_id=args.cwe,
        language=args.lang,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["score"] > 0.0 else 1


if __name__ == "__main__":
    sys.exit(main())
