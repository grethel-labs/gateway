# Changelog

## Unreleased

- New logo in the family of OpsTend's mark (`assets/brand/`, [branding](docs/branding.md)). The README is rewritten with diagrams drawn by excaliplant from `docs/diagrams/*.puml`; `scripts/render-diagrams.sh` renders them, and `tests/test_diagrams.py` checks that the drawings match their sources.
- Initial documentation and local validation scaffold; deployment is not implemented.
- Proposed OpsTend network contract (`integration/opstend/`): the ports external OpsTend hosts need and how that fits NetBird. Not tested against a NetBird deployment.
- Documentation states what exists, without plans. `capabilities.planned` in `service.yaml` is renamed to `not_implemented`. The shared architecture diagram and the references to the `edge` repository are removed.
