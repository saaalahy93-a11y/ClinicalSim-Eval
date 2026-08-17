# ClinicalSim-Eval Implementation Plan

> **For agentic workers:** implement test-first and keep all examples synthetic.

**Goal:** Publish a credible v0.1 evaluation toolkit suitable for open-source use and an OpenAI open-source-fund application.

**Architecture:** Python package with independent evaluator modules, a typed synthetic case schema, JSON reporting, and a small CLI. Provider-specific LLM integration is deliberately deferred from v0.1 so the deterministic core is independently testable.

**Tech Stack:** Python 3.10+, pytest, Ruff, GitHub Actions.
