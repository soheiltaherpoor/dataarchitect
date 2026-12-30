# DataArchitect

Design data models, integrity rules and reversible database migrations with operational evidence. English and Persian agent skill.

## Quick start

Place the repository in a directory named `dataarchitect` under the skills directory supported by your agent. For a project using the `.agents/skills` layout, run from its root.

```sh
git clone https://github.com/soheiltaherpoor/dataarchitect.git .agents/skills/dataarchitect
```

Select the skill in your host or use its explicit invocation syntax.

```text
$dataarchitect Model reassignment history for support cases while retaining the current owner.
```

Ask in English or Persian. For a Persian response with English deliverables, specify those choices in the request. Keep repository documentation in English. The skill works without a hosted service or other skills. Agent features and tool permissions depend on your host.

## Expected deliverables

| Step | Focus | Output |
| --- | --- | --- |
| 1 | Semantics | Glossary and ER diagram |
| 2 | Integrity | Schema proposal and examples of allowable state transitions |
| 3 | Access | Access-pattern matrix with expected trade-offs |
| 4 | Migration | Migration stages with lock, duration and space assumptions |
| 5 | Recovery | Recovery runbook and integrity checks |

### Example decision

Represent assignment history separately from the current owner. Record effective time and a stable sequence for changes sharing a timestamp.

**Acceptance check** — Concurrent reassignment must leave exactly one current owner and a consistent latest history event after commit.

Never assume a migration rollback restores lost or transformed data.

## Offline utility

Reconcile approved synthetic projections before and after a data change by stable ID. Keep production records outside the tool.

Run from this repository with Python 3.10 or newer. Only the standard library is required. The helper reads one local file and prints JSON. It never invokes an agent, deploys changes or sends data over the network.

```sh
python3 -I scripts/check.py --self-test
python3 -I scripts/check.py --example
python3 -I scripts/check.py --input /path/to/input.json
```

Sample input

```json
{
  "before": [
    {
      "id": "A",
      "value": 30
    },
    {
      "id": "B",
      "value": 10
    }
  ],
  "after": [
    {
      "id": "A",
      "value": 30
    },
    {
      "id": "B",
      "value": 11
    }
  ]
}
```

Expected result

```json
{
  "missing": [],
  "added": [],
  "changed": [
    "B"
  ]
}
```

Use synthetic or redacted records. Keep input under 2 MB. Record collections support up to 2,000 entries. A successful exit means the utility computed a result. Inspect the result for gaps before making a decision.

## Verification and integration

1. Run the self-test and reproduce the example result.
2. Repeat the sample request in Persian. Check that the explanation follows the user's language, identifiers stay stable and unverified items are visible.
3. Remove a required evidence source. The agent should describe the limitation and continue independent work without inventing an outcome.

[Skill instructions](SKILL.md) · [Local utility](scripts/check.py)

Optional handoffs to [`$architect`](https://github.com/soheiltaherpoor/architect) · [`$apistudio`](https://github.com/soheiltaherpoor/apistudio) · [`$shipit`](https://github.com/soheiltaherpoor/shipit). Integrations depend on the capabilities available in your host.

## Changelog

**1.0.0** — Initial release with bilingual agent instructions, domain workflow, worked example and offline checks.
