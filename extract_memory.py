#!/usr/bin/env python3
"""Minimal last-JSON-object extractor for agent memory blocks."""
import json
import re
import sys

def extract(text: str):
    matches = list(re.finditer(r'\{[\s\S]*?\}(?=\s*$)', text))
    if not matches:
        matches = list(re.finditer(r'\{[^{}]*\}', text))
    if not matches:
        return None
    try:
        return json.loads(matches[-1].group())
    except json.JSONDecodeError:
        return None

if __name__ == "__main__":
    data = sys.stdin.read() if len(sys.argv) == 1 else open(sys.argv[1]).read()
    result = extract(data)
    print(json.dumps(result, indent=2) if result else "No memory block found")
