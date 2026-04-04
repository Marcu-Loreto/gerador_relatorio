# Schema - Evals JSON

```json
{
  "skill_name": "string",
  "evals": [
    {
      "id": "number",
      "prompt": "string",
      "expected_output": "string",
      "files": ["string"],
      "assertions": [
        {
          "name": "string",
          "type": "exact|contains|regex|json|file_exists",
          "expected": "string",
          "metadata": {}
        }
      ]
    }
  ]
}
```

# Schema - Grading JSON

```json
{
  "eval_id": "number",
  "eval_name": "string",
  "prompt": "string",
  "expected_output": "string",
  "expectations": [
    {
      "text": "string",
      "passed": "boolean",
      "evidence": "string"
    }
  ]
}
```

# Schema - Benchmark JSON

```json
{
  "skill_name": "string",
  "iteration": "number",
  "timestamp": "ISO8601",
  "configs": [
    {
      "name": "string",
      "evals": [
        {
          "id": "number",
          "name": "string",
          "pass_rate": "number",
          "mean_time_seconds": "number",
          "mean_tokens": "number"
        }
      ],
      "aggregate": {
        "pass_rate": "number",
        "mean_time_seconds": "number",
        "std_time": "number",
        "mean_tokens": "number",
        "std_tokens": "number"
      }
    }
  ],
  "deltas": [
    {
      "metric": "string",
      "config_a": "string",
      "config_b": "string",
      "delta_pct": "number"
    }
  ]
}
```

# Schema - Timing JSON

```json
{
  "total_tokens": "number",
  "duration_ms": "number",
  "total_duration_seconds": "number"
}
```

# Schema - Feedback JSON

```json
{
  "reviews": [
    {
      "run_id": "string",
      "feedback": "string",
      "timestamp": "ISO8601"
    }
  ],
  "status": "complete|pending"
}
```

# Schema - Eval Metadata JSON

```json
{
  "eval_id": "number",
  "eval_name": "string",
  "prompt": "string",
  "assertions": []
}
```
