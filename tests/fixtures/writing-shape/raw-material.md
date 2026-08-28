# Fixture: selector boundary investigation

## Input

The project contains a `Selector` that chooses one handler from a registry. The original note says the selector should return `None` when no handler matches. It does not say whether a handler that raises an exception should be retried.

## Observed run

Command:

```text
pytest tests/test_selector.py -q
```

Result:

```text
3 passed in 0.18s
```

The tests cover an exact match, no match, and a malformed registry entry. They do not cover retry behavior.

## Decision

For the current iteration, the implementation keeps selection separate from retry policy. Retry policy is intentionally out of scope.

## Planned work

Add a real registry fixture in the next iteration. No performance measurement was recorded.
