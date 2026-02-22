<!-- GitHub Copilot / AI agent instructions tailored to the SOD-Matrix repo -->
# GitHub Copilot Instructions — SOD-Matrix

Purpose
- Help engineers and AI agents become productive quickly in this repository.

Repository snapshot
- This repository currently contains only a brief README: [README.md](README.md). The default branch is `main`.
- No `src/`, `tests/`, `package.json`, `pyproject.toml`, `Dockerfile`, or CI configs were found when this guidance was created.

First steps for an agent
- Start by listing the repository root and searching for common project files: `src/`, `app/`, `cmd/`, `package.json`, `pyproject.toml`, `requirements.txt`, `Dockerfile`, `Makefile`, and `.github/workflows`.
- If only `README.md` exists (as here), open it to confirm project intent and ask the repository owner for missing context before implementing major changes.

What to look for and why
- Project layout: prefer adding a `src/` or language-specific top-level folder (e.g., `python/`, `js/`) rather than scattering code at root.
- Build/test commands: if there are no scripts, do not invent a build system without confirmation — instead propose a small, explicit plan in an issue or PR.
- CI: absence of `.github/workflows` means no discovered automated tests or checks; mention this in PR descriptions and recommend adding basic CI when appropriate.

Conventions for edits and PRs
- Keep changes minimal and self-contained. For new features, include a short README update that explains purpose and sample run/build steps.
- Commit message style: brief imperative subject (50 chars max) and an optional body explaining rationale.
- PR description: include what changed, why, local verification steps, and any follow-up tasks (e.g., add CI, add tests).

Examples (based on this repo)
- If adding source code, create `src/` and update `README.md` with a "Getting started" snippet and the exact command(s) to run or build the project.
- If introducing Python, add `pyproject.toml` or `requirements.txt` plus a `tests/` folder with pytest and a minimal `tox` or GitHub Actions workflow.

When to ask the owner
- When the README is minimal (like today), ask for: intended language/runtime, preferred packaging/build tool, and any existing design docs.

Files to reference when exploring
- README: [README.md](README.md)

If you update this guidance
- If you add opinionated workflows (CI, language choice, build), update this file to reflect the new discoverable patterns.

Contact / next steps
- After making substantial changes, open a draft PR and request reviewer guidance rather than merging large design decisions without maintainers' input.
