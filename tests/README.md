# Revision-scoped engineering tests

Tests exercise rendering and accessibility, figure/communication transfer, CLI plans and offline console, cross-repo evidence and maintenance scanner limits; test_observable_offline.js needs the optional Node environment. Test definitions are current verification tools, not stored execution receipts; fixture outputs are transient.

**Maintenance:** Change with implemented behavior and new reproducible regressions, and run the supported Makefile targets with actual environment. Do not treat an unexecuted or skipped check as passing.

## Governing references

- [Local test entries](../Makefile)
- [Current engineering contract](../docs/01-source-and-explanation/README.md)

## Retained contents

- [test_accessibility.py](test_accessibility.py)
- [test_agent_plan.py](test_agent_plan.py)
- [test_all.py](test_all.py)
- [test_cross_repo_contract.py](test_cross_repo_contract.py)
- [test_maintenance_scan_scope.py](test_maintenance_scan_scope.py)
- [test_negative_control_evidence.py](test_negative_control_evidence.py)
- [test_observable_offline.js](test_observable_offline.js)
- [test_render_integration.py](test_render_integration.py)
- [test_tool_cli.py](test_tool_cli.py)
- [test_tool_ui.py](test_tool_ui.py)
