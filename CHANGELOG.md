# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.0] - 2026-02-24

### Changed
- Renamed package from `linkedin-client` to `qodev-linkedin-api` for PyPI publication
- Import name remains `linkedin` — no breaking change for existing code

### Added
- PyPI publishing via GitHub Actions with OIDC Trusted Publishers on `v*` tags
- `make build` target
- `Homepage` and `Changelog` URLs in package metadata

## [0.2.0] - 2026-02-23

### Added
- `get_invitations()` and `get_outgoing_invitations()` methods
- `get_changelog()` method for API change tracking
- `Invitation` and `ChangeLogEntry` models
- `normalize_linkedin_url()` utility function

## [0.1.0] - 2026-02-22

### Added
- Initial release
- Async LinkedIn API client with `LinkedInClient`
- `get_connections()` and `get_inbox()` methods
- `Connection` and `Message` models
- Typed error hierarchy: `LinkedInError`, `AuthenticationError`, `RateLimitError`, `APIError`
- Pydantic models with full type annotations
