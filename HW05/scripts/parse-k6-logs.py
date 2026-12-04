#!/usr/bin/env python3
"""Stream k6 exports and print a Markdown report. Retain durations for exact quantiles."""

import csv
import json
import math
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "results" / "raw-logs"
RUNS = {"Load": "json", "Stress": "json", "Spike": "json", "Endurance": "csv"}
SAMPLE_LIMIT = 150
SAMPLE_METRICS = {"http_reqs", "http_req_duration"}
METRICS = SAMPLE_METRICS | {"http_req_failed"}


def points(path):
    with path.open(encoding="utf-8", newline="") as source:
        if path.suffix == ".csv":
            for row in csv.DictReader(source):
                metric = row["metric_name"]
                if metric in METRICS:
                    tags = {k: v for k, v in row.items()
                            if k not in {"metric_name", "timestamp", "metric_value"} and v}
                    yield {"type": "Point", "metric": metric, "data": {
                        "time": row["timestamp"], "value": float(row["metric_value"]), "tags": tags}}
        else:
            for line in source:
                record = json.loads(line)
                if record["type"] == "Point" and record["metric"] in METRICS:
                    yield record


def timestamp(value, is_csv):
    return float(value) if is_csv else datetime.fromisoformat(value).timestamp()


def percentile(sorted_values, fraction):
    if not sorted_values:
        return math.nan
    index = (len(sorted_values) - 1) * fraction
    lower = math.floor(index)
    upper = math.ceil(index)
    return sorted_values[lower] + (sorted_values[upper] - sorted_values[lower]) * (index - lower)


def analyze(path):
    totals = defaultdict(Counter)
    durations = defaultdict(list)
    failures = Counter()
    starts, ends = math.inf, -math.inf
    buckets = Counter()
    samples = defaultdict(list)
    errors = []
    for record in points(path):
        metric = record["metric"]
        data = record["data"]
        tags = data["tags"]
        name = tags.get("name") or "(untagged)"
        status = str(tags.get("status") or "unknown")
        value = data["value"]
        if metric == "http_req_failed":
            failures[name] += int(value)
            continue
        if metric == "http_req_duration":
            durations[name].append(value)
        time = timestamp(data["time"], path.suffix == ".csv")
        bucket = math.floor(time / 10)
        if metric == "http_reqs":
            totals[name][status] += int(value)
            starts, ends = min(starts, time), max(ends, time)
            buckets[bucket] += int(value)
        if status != "200" and len(errors) < SAMPLE_LIMIT:
            errors.append(record)
        if len(samples[bucket]) < SAMPLE_LIMIT:
            samples[bucket].append(record)

    if not totals:
        raise ValueError(f"No HTTP requests in {path.name}")
    for name, statuses in totals.items():
        if statuses.total() != len(durations[name]):
            raise ValueError(f"{path.name}: request and latency counts differ for {name}")
    span = ends - starts
    if span <= 0:
        raise ValueError(f"{path.name}: request time span is zero")
    peak = max(buckets, key=buckets.get)
    print(f"## {path.stem}\n")
    print(f"Request span: **{span:.3f} s**. Peak 10-second bucket: **{buckets[peak]} requests**.\n")
    print("| Endpoint | Requests | RPS | Min | Avg | Med | p90 | p95 | Max | HTTP failures | Status counts |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
    total_statuses = sum(totals.values(), Counter())
    total_durations = [value for values in durations.values() for value in values]
    for name in [*sorted(totals), "All requests"]:
        overall = name == "All requests"
        statuses = total_statuses if overall else totals[name]
        values = sorted(total_durations if overall else durations[name])
        failed = failures.total() if overall else failures[name]
        count = statuses.total()
        stats = [values[0], math.fsum(values) / count, *(percentile(values, q) for q in (.5, .9, .95)), values[-1]]
        codes = ", ".join(f"{status}: {n}" for status, n in sorted(statuses.items()))
        metrics = " | ".join(f"{value:.3f}" for value in stats)
        print(f"| {name} | {count} | {count / span:.3f} | {metrics} | {failed} ({failed / count:.2%}) | {codes} |")
    print()
    return errors, samples[peak]


def main():
    print("# k6 ground-truth metrics\n")
    print("Counts sum `http_reqs` values. HTTP failures sum `http_req_failed` values.")
    print("Latency is in milliseconds. Quantiles use linear interpolation on sorted raw samples.")
    print("RPS divides request count by the first-to-last HTTP request timestamp span for the run.")
    print("CSV timestamps have one-second resolution. k6 summaries can use a different duration denominator.\n")
    results = [analyze(RAW / f"23120242_{run}_20261130.{extension}")
               for run, extension in RUNS.items()]

    def interleave(series):
        for index in range(SAMPLE_LIMIT):
            for run, records in zip(RUNS, series):
                if index < len(records):
                    yield run, records[index]

    selected = []
    seen = set()
    for quota, candidates in [(SAMPLE_LIMIT // 2, interleave([r[0] for r in results])),
                              (SAMPLE_LIMIT, interleave([r[1] for r in results]))]:
        for run, record in candidates:
            key = (run, id(record))
            if key in seen:
                continue
            seen.add(key)
            selected.append({"source_run": run, **record})
            if len(selected) == quota:
                break
    if len(selected) != SAMPLE_LIMIT:
        raise ValueError(f"Expected {SAMPLE_LIMIT} trace records, found {len(selected)}")
    sample_path = RAW / "sampled_raw_traces.ndjson"
    with sample_path.open("w", encoding="utf-8") as output:
        for record in selected:
            output.write(json.dumps(record, ensure_ascii=False) + "\n")
    non_200 = sum(record["data"]["tags"].get("status") != "200" for record in selected)
    print(f"Trace sample: **{len(selected)} points**, including **{non_200} non-200 points**. "
          "Error points are prioritized and the remaining slots draw from each run's busiest 10-second bucket. "
          "Point counts differ from request counts. CSV rows are represented as Point records with their original timestamp string.")


if __name__ == "__main__":
    main()
