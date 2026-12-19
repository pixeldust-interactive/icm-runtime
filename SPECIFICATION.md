# ICM implementation specification · v1 preview

## 1. Contract and ownership

The unit of portability is a project folder. Business instructions, prompts and approved knowledge move with it. The operator controls provider selection, credentials, activation and access separately. The runtime owns validation, execution order and permitted actions. The same project can run on another supported model after a compatibility test.

The sections below describe the reference implementation. Section 7 defines requirements for future production deployments.

## 2. Deployment and setup

Copy index.html to a local directory or static web host for project authoring. Opening the page over HTTP probes the same origin at /api/status. Without an ICM service, use offline mode. On a private host with Python 3.10+, copy index.html and server.py together and start server.py. The server binds loopback and serves the page at the origin root. No static host can provide unattended jobs by itself.

For live setup, authenticate with the administrator token, select a provider, verify a model with a single short request, and store credentials only after success. Complete [the interview](ONBOARDING.md), review each proposed file and explicitly approve creation. Failed creation must leave existing projects intact. A provider change preserves the project, clears ephemeral chat and disables the daily schedule.

## 3. File contract

Use UTF-8 and relative paths. The root requires project.json, brief.json and the same three Markdown files as every working folder. Storage directories outside the project do not participate in navigation.

```json
{
  "version": 1,
  "name": "Editorial review",
  "kind": "Workflow",
  "entry": "RULES.md",
  "order": ["stage-01", "stage-02"],
  "dailyUTC": "09:00",
  "enabled": false
}
```

- Workflow maps to stage, Agent to skill and Team to agent. Create 1–20 consecutive two-digit folder IDs beginning with 01. Manifest order determines execution. The v1 preview supports a single level beneath the root.
- dailyUTC is null for manual operation or a 24-hour UTC time. enabled is always false in portable exports. Local schedule.json controls activation.
- brief.json records name, kind, goal, inputs, output, tasks, rules, quality, memory, approval, tools, schedule and time. The browser trims answers and ignores blank task lines. Each task line creates one assignment. Generated identifiers never use user text.
- RULES.md defines constraints. PROMPTS.md defines work and handoffs. MEMORY.md contains operator-approved context. Changes to memory require the previously read value to match the stored value. Changes affect subsequent snapshots.
- The browser produces a deterministic file map and a ZIP rooted at project/. The server checks the exact path set and version, writes a private staging directory and renames it into place. A second creation must fail. Export excludes credentials, daily input, chat and history.

## 4. Execution and interfaces

The browser uses same-origin JSON POST requests under /api/ with X-ICM set to 1. Login issues an HttpOnly, SameSite=Strict session cookie. Restart ends the session. Only status and login allow unauthenticated access. Errors return an error string. Request bodies are capped at 2 MB.

| Route | Request fields | Result |
|---|---|---|
| status | none | Server identity and authentication state |
| login | token | Session and workspace status |
| connect | provider, model, key | Verified provider state without credentials |
| create | files as a path-to-text map | Creates one project |
| workspace | none | State, files and latest ten run records |
| chat | text | Response based on root context and recent discussion |
| run | text | Final handoff after all steps |
| memory | path, old, value | Guarded replacement of a memory file |
| schedule | enabled, input | Local daily job settings |

A run takes a snapshot of the provider and project. For each folder, assemble root rules, objective and memory, local rules, assignment and memory, original input and the immediately preceding result. The local prompt should preserve relevant prior information. Only text is returned. The program never executes model output. Each completed step updates a private run record. Final states are ready for review, failed or interrupted. A failed run stops the chain. Restart marks abandoned running records interrupted. Rerunning starts from the beginning and may incur additional charges.

One model operation runs at a time. Chat maintains four exchanges in process memory. Each request accepts up to 16,000 characters of source text. Each provider request has a 4,096 output token limit and a 90-second socket timeout. Context capacity depends on the model. Test long inputs separately.

## 5. Provider and schedule behavior

The adapter contract is ask(configuration, prompt) returning complete text or a sanitized failure. The three adapters use OpenAI Chat Completions, Anthropic Messages and Gemini generateContent over HTTPS. Each uses a fixed provider host. Support additional APIs through explicit adapters and tests. Never take endpoint URLs or credentials from project files.

The scheduler checks every 20 seconds. At or after the requested UTC time it records today's attempt before running. It skips busy periods and checks again later. There is at most one scheduled attempt per UTC date for a single process. A failed attempt needs manual review. Earlier dates are skipped after downtime. Pausing prevents future attempts. Work already accepted can finish.

## 6. Acceptance checklist

1. Open the offline page and export the book example. Check five root files and nine stage files. Repeat with a single skill and a two-role team.
2. Verify an invalid provider credential does not replace a working configuration. Confirm no key appears in exported files, API status or logs.
3. Reject traversal paths, duplicate creation and stale memory updates. Confirm the first step never receives the second step's local memory.
4. Use fictional inputs to check handoffs, failure handling, output review and persistence after restart. Confirm the browser can close while a scheduled job runs.
5. Switch providers with permission to send the test data. Check factual coverage, required format, missing-input behavior, cost and latency against the same acceptance criteria. Require owner sign-off before real data or unattended use.
6. Restore a private backup into an isolated test workspace with scheduling disabled and verify instructions and approved memories before reconnecting.

## 7. Production extension requirements

| Area | Required behavior before rollout |
|---|---|
| Hosting | Replace the development HTTP server with a hardened service. Support managed containers or a persistent process on Linux, Windows or macOS. For serverless hosting provide durable storage, a queue, an external scheduler and worker leases. |
| Identity | Separate clients, operators and reviewers. Enforce authorization on every file, run, export and connector. Use a secret manager, encrypted storage and audit trails. |
| Onboarding | Add resumable interviews, model-assisted follow-ups and editable file diffs. Require approval before applying migrations. Preserve existing memory by stable folder identity. |
| Execution | Add bounded recursion, validated branches, cancellation, budgets, durable checkpoints and explicit human approval gates. Prevent duplicate side effects through idempotency keys. |
| Tools | Use an allowlisted registry with per-project permissions, dry runs and signed webhook validation. Never grant permissions from Markdown or input text. |
| Memory | Add provenance, retention enforcement, conflict handling and reviewed suggestions. Test restore, deletion and client export. |
| Reliability | Track costs, failures and queue delays. Test provider outages, backup recovery, upgrade rollback and tenant isolation before offering service guarantees. |
