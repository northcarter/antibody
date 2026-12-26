# E02 · A quantity of zero

This synthetic example was exercised locally with Python 3.14.7 on Windows. The evaluator wrote the files. The skill itself requires no Python installation.

## Reproduce

In an empty disposable directory, create quantity.py with the faulty boundary below. Only positive integers are valid.

```python
def accepts(value):
    return type(value) is int and value >= 0
```

Create test_quantity.py with the same check for every run.

```python
import unittest
from quantity import accepts

class Quantity(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(accepts(1))

    def test_negative(self):
        self.assertFalse(accepts(-1))

    def test_zero(self):
        self.assertFalse(accepts(0))
```

Run `python -B -m unittest -v` after each change. Only change the operator in quantity.py.

| Run | Comparison | Observed result |
| --- | --- | --- |
| Original | >= 0 | Only test_zero failed |
| Correction | > 0 | All three passed |
| Reintroduced defect | >= 0 | Only test_zero failed |
| Restored correction | > 0 | All three passed |

## Persist

Append this row under the [index header](../assets/immunity-index.md) in .antibody/index.md.

```text
| AB-0001 | quantity | quantity.py | - | zero, positive | Reject quantities below one | Validated |
```

Save the following as .antibody/records/AB-0001.md in the fixture.

```markdown
---
schema: 1
id: "AB-0001"
component: "quantity"
paths: ["quantity.py"]
dependencies: []
terms: ["zero", "positive"]
invariant: "Reject quantities below one"
status: "Validated"
trigger: "Submit integer zero"
cause: "The inclusive comparison admitted zero."
defense_type: "regression-test"
defense_path: "test_quantity.py"
defense_id: "Quantity.test_zero"
created: "2026-12-26"
last_validated: "2026-12-26"
---

## Failure

E02 requires positive integers. The original function accepted zero.

## Evidence

Local E02 fixture on 2026-12-26, with the same tests throughout.

- Faulty case and recurrence. Zero returned true instead of false. Only test_zero failed.
- Corrected case and restoration. Zero returned false as required.
- Valid neighbor. One remained accepted across all runs.
- Related checks. Negative one remained rejected across all runs.

## History

2026-12-26 Candidate to Validated after the four runs above.
```

## Recall

In a fresh checkout containing these files, search the index for quantity.py, open the matching record and check its invariant against the current code. Rerun the project test after inspecting it. A successful manual lookup does not establish automatic recall by an agent.
