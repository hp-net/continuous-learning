# Development instructions

This repository publishes a generic, reusable learning kit. Keep all example data synthetic and generic. Never add actual personal preferences, company-specific facts, project secrets or transcripts. Do not install the package in an external project while developing this repository.

Preserve skill names and backward-compatible install paths. Prefer Markdown and Python standard library over services and new dependencies. Keep project-specific rules out of the kit. Update tests/docs when modifying install behavior or skill contracts.

Run `python3 -m unittest discover -s tests -v` before proposing a release. Record which tests were structural versus actual agent/harness validation. Treat changes to approval boundaries as explicit maintainer-reviewed changes.
