#!/usr/bin/env python3
"""Summarize a Newman JSON report without copying response bodies or secrets."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', type=Path, default=ROOT / 'reports/newman-report.json')
    parser.add_argument('output', nargs='?', type=Path, default=ROOT / 'reports/ground-truth-metrics.md')
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding='utf-8'))
    run = data['run']
    stats = run['stats']
    requests = stats['requests']
    assertions = stats['assertions']
    total, failed = assertions['total'], assertions['failed']
    skipped = sum(1 for execution in run.get('executions', [])
                  for assertion in execution.get('assertions', []) if assertion.get('skipped'))
    lines = ['# Newman ground-truth metrics', '', f'- Requests: {requests["total"]} (failed: {requests["failed"]})',
             f'- Assertions: {total} total, {total-failed-skipped} passed, {failed} failed, {skipped} skipped', '', '## Failed assertions', '']
    failures = [f for f in run.get('failures', []) if f.get('error', {}).get('test')]
    if not failures:
        lines.append('None recorded.' if not failed else 'Failure details were not included in the report.')
    for f in failures:
        error = f['error']
        name = str(error.get('test', 'Unnamed assertion')).replace('\n', ' ')[:200]
        source = str(f.get('source', {}).get('name', 'Unknown request')).replace('\n', ' ')[:200]
        # Assertion names identify failures; raw error messages and response bodies may contain credentials.
        lines.append(f'- {name} — request: {source}')
    non_assertion = len(run.get('failures', [])) - len(failures)
    lines += ['', f'Other Newman failures (request/script): {non_assertion}', '']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text('\n'.join(lines), encoding='utf-8')
    print(f'Summary written to {args.output}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Cannot parse Newman report: {exc}', file=sys.stderr)
        sys.exit(1)
