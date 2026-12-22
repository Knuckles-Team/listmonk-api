# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.4.0] - 2026-12-22

### Breaking
- Every tool that changes listmonk is served as destructive and asks for a confirmation. New in that list: `listmonk_create_campaign`, `listmonk_create_list`, `listmonk_create_subscriber`, `listmonk_edit_list`, `listmonk_import_subscribers`, `listmonk_set_default_template`, `listmonk_transactional_message` and `listmonk_upload_media`.
- `listmonk_set_campaign_status` is removed. Use `listmonk_start_campaign`, `listmonk_pause_campaign` or `listmonk_cancel_campaign`.

### Changed
- `listmonk_ingest` is declared `write`: it reads listmonk and changes only the graph.
- The wheel holds only the `listmonk_api` package.

## [2.3.10] - 2026-12-03

### Changed
- Land the token authorization scheme, credential shapes and username wiring rows with their bound tests.

## [2.3.9] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [2.3.8] - 2026-10-30

### Changed
- Require `scion-sdk>=0.6.4,<0.7.0`; `uv.lock` relocked.

## [2.3.6] - 2026-10-26

### Added
- Canonical spec-delivery Pages publication and a packaged connector development skill.

## [2.3.5] - 2026-10-24

### Changed
- Central connector migration: requires `agent-connector-sdk>=0.5.4`; server bootstrap, version, containers, ontology artifacts, security scaffold and pre-commit config are provided centrally.

## [1.13.0] - 2026-05-22

### Added
- **Bidirectional Concept Traceability**: Embedded concept trace tags (`CONCEPT:CE-012` Actionable Reporting, `CONCEPT:CE-014` SDD Handoff) in MCP registrations and core managers.
- **Detailed Environment Configurations**: Added complete environment variable documentation in both `README.md` and `.env.example` to support OAuth/OIDC, Eunomia Policies, and OpenAPI credentials.
- **Robust Test Coverage**: Added intensive unit test suites for all client subclasses, FastMCP tools, argument parsing CLI utilities, and exception-handling paths, raising coverage to 98%.

### Changed
- **Modular Refactoring**: Split legacy monolithic `listmonk_api.py` client wrapper into specialized sub-API managers under `listmonk_api/api/` (`Campaigns`, `Subscribers`, `Lists`, `Media`, `Templates`, `Imports`, `Transactional`).
- **Unified Interface**: Combined all modular sub-clients into a clean, modern `ListmonkAPI` class via subclassing.
- **Documentation Realignment**: Re-wrote `docs/index.md` to prune legacy ServiceNow references and accurately document active Listmonk endpoints, tags, and tools.

### Fixed
- **Tool Toggle Typos**: Fixed mismatch where env vars documented as `LISTMONK_SUBSCRIBERS_TOOL` were actually parsed as `LISTMONK_SUBSCRIBERSTOOL` in Python.
- **Dependency Warnings**: Suppressed requests / urllib3 / chardet configuration mismatch logs.

---

## [0.6.0] - 2026-05-18

### Added
- **Initial FastMCP Server Integration**: Basic implementation of action-routed tools for subscriber, list, campaign, and template management.
- **Initial Docker Orchestration**: Containerized runtime with docker-compose mapping server and agent services.
