# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- (planned) Improved unknown command handling inside active app context (suggestions + numeric selection)

### Changed
- (planned) Documentation updates and per-app READMEs

## [0.2.0] - 2025-12-14

### Changed
- Integrated `apply_app_workflow` into all command entry points (WebSocket/REST/shell) (`backend/main.py`).
- Improved sales dashboard month/year filter rendering (`ViewGenerator._generate_sales_view`).
- Attached `active_app` metadata to unrecognized intents to keep app context (`backend/app_workflow_router.py`).

### Documentation
- Reworked `TODO.md` into a structured list with statuses.
