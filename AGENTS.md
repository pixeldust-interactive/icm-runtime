# Working on this repository

These instructions apply to coding assistants maintaining ICM Runtime. Client project instructions live in the project directories described in FOLDER-STRUCTURE.md.

## Before editing

- Read README.md and the relevant sections of SPECIFICATION.md. Check the current branch and working tree. Preserve unrelated changes.
- Locate the behavior first. index.html contains the interview, file templates, ZIP writer and UI. server.py contains HTTP handlers, provider calls, storage and scheduling. test_server.py covers runtime contracts.
- Keep proposed capabilities in ROADMAP.md separate from implemented behavior. Verify claims against the current code.

## Implementation boundaries

- Preserve direct browser opening and offline export without external scripts or network dependencies. Escape user text in generated HTML.
- Keep credentials and client data outside the repository and web root. Use disposable workspaces, synthetic input and mocked providers. Never print credentials or copy real records into issues or fixtures.
- Preserve the distinction between trusted operator settings and project content. Treat model output as data. Validate file paths and project shape before writes. Protect existing projects and memory from accidental replacement.
- Coordinate changes to browser templates, server validation, tests and documentation. Include migration and rollback notes for changes to saved data. Keep provider-specific logic in the adapter layer.

## Before handoff

Run `python3 -m unittest -v` from the repository root for runtime changes. Use the browser checks in CONTRIBUTING.md for UI changes. Verify documentation links for changed guides. Review the final diff for sensitive files and unintended edits. Report tests run, tests skipped, remaining limitations and any deployment steps. Follow the maintainer's instructions for publishing.

[Architecture](ARCHITECTURE.md) · [Contribution workflow](CONTRIBUTING.md)
