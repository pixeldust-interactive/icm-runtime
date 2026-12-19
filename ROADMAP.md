# Roadmap

This is a proposed development order. Dates and provider certifications remain open.

## Available in the preview

- Browser interview, book example, local review and ZIP export.
- Private Python server with one project, a provider connection check, chat and ordered text execution.
- OpenAI, Anthropic and Gemini text adapters. Automated tests use simulated responses.
- Operator-edited memory, daily UTC attempts and private run records.

## Proposed next steps

| Priority | Work | How to demonstrate completion |
|---|---|---|
| 1. Project maintenance | Validate imports, preview changes and preserve memory when editing a project | Round-trip an export and reject an invalid archive without changing the original |
| 2. Provider portability | Add repeatable comparisons, usage reporting and budget limits | Run the same fictional case on two approved providers, show costs and stop at the configured limit |
| 3. Reliable execution | Add checkpoints, cancellation, retries and human review gates | Interrupt after the outline and resume drafting only after an authorized approval |
| 4. Client deployment | Add secret storage, scoped identities, audit records and backup restoration | Restore one client in isolation and demonstrate denial of another client's files |
| 5. Business integrations | Add scoped connectors, signed events and duplicate protection | Replay one event twice and verify a single approved action |

## Longer-term design questions

Can nested folders keep context bounded? How should the runtime distinguish shared memory from role-specific confidential data? Which provider capabilities can be negotiated before starting a run? Proposals should include a concrete workflow and a test showing the improvement.

For production work, use the [extension requirements](SPECIFICATION.md#7-production-extension-requirements) and [security guidance](SECURITY.md) together. [Contribute](CONTRIBUTING.md) · [Home](README.md)
