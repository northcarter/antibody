# Evaluation results

Baseline skill revision d451ca3. Installation evidence is reported [separately](installation.md).

## Local controls

Windows, Python 3.14.7, standard library only. The [test suite](test_controls.py) passed 7 of 7 checks using the [documented command](rubric.md).

| Case | Faulty observation | Corrected observation | Valid or adjacent case |
| --- | --- | --- | --- |
| E01 | Two pending clicks sent two requests | One request | Two requests across completion |
| E02 | Zero accepted | Zero rejected | One accepted, negative one rejected |
| E03 | Missing row after reopening SQLite | Level 7 persisted | Level 0 persisted |
| E04 | Missing option returned false | Default returned true | Explicit true preserved |
| E05 | Movement allowed while paused | Movement blocked | Playing allowed, dead blocked |
| E09 | Permanent lock sent one request | Completion allowed two | Legitimate retry |
| Registry | Schema alignment check | Seven index columns matched record metadata | No agent involved |

These checks establish that the examples distinguish selected behaviors and the templates agree on field order. They do not exercise skill selection, browser rendering, a game engine or model reasoning.

## Agent trials

No agent trials were completed. A later [release check](release.md) was blocked before testing. See the [E02 replay](../examples/quantity.md) for separate local evidence. The comparative rates, retrieval accuracy, context overhead and safety behavior remain unmeasured. E06, E07, E08 and E10 have [manual procedures](scenarios.md) only. No performance improvement is claimed.
