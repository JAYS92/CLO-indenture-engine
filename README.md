# Indenture-to-CLO Engine

Turns CLO indenture language into structured deal terms, then runs compliance tests
and a payment waterfall on a loan pool. Built from first principles.

Status: Sprint 0 (setup). Data in `data/` is synthetic.

## Layout
- `data/` loans, tranches, config, scenarios, expected results
- `schema/` typed deal terms
- `engine/` pool metrics, coverage tests, waterfall
- `extract/` rule-based and LLM extractors
- `tests/` one test per scenario and edge case
- `docs/` notes written in my own words
