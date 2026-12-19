# How ICM runs a project

## From interview to files

```mermaid
flowchart LR
  A[Interview answers] --> B[Browser templates]
  B --> C[Review file contents]
  C --> D[Download project ZIP]
  C --> E[Approve in server mode]
  E --> F[Validate names and order]
  F --> G[Private project directory]
```

Both modes use the same build function in [index.html](index.html). Each nonblank task line produces one assignment. Templates generate the Markdown without calling a model. The browser can package the result locally. In server mode, creation requires authentication and a verified connection. The server writes to a temporary directory and renames it into place, refusing to overwrite an existing project.

## One run, two steps

```mermaid
sequenceDiagram
  participant O as Operator or scheduler
  participant R as Runtime
  participant F as Private files
  participant M as Selected model
  O->>R: Start with source text
  R->>F: Read configuration and project snapshot
  F-->>R: Root context and ordered assignments
  R->>M: Root + first folder + source
  M-->>R: First result
  R->>F: Save progress
  R->>M: Root + second folder + source + first result
  M-->>R: Final draft
  R->>F: Mark ready for review
  R-->>O: Return draft
```

Only the immediately preceding result travels forward automatically. If a third step needs the first step's citations, require the second step to preserve them. The runtime loads each folder's own memory for that step. A handoff may repeat details from earlier memory, so folder boundaries cannot enforce confidentiality.

## State and lifetime

| State | Where it lives | When it changes |
|---|---|---|
| Instructions and approved memory | ICM_HOME/project/ | Creation, manual edits or memory saves |
| Provider ID, model and key | ICM_HOME/connection.json | Successful verification |
| Daily input, activation and attempt date | ICM_HOME/schedule.json | Toggle or daily attempt |
| Outputs and status | ICM_HOME/runs/ | After each step and on completion or failure |
| Chat context | Process memory | Last four exchanges, cleared on restart or reconnection |

Chat uses root context and recent exchanges. It does not automatically inspect run history or local step memory. Paste the draft you want to discuss. Reconnecting changes the provider for future calls and pauses scheduling. A run already in progress uses its starting snapshot.

## Operational boundaries

[server.py](server.py) serializes executions in one process. A second manual run while busy receives an error. The daily scheduler checks again later if busy. It records an attempt before execution. A crash can therefore leave an interrupted record and no automatic retry that day. Check history before manually rerunning to avoid duplicate charges.

Each provider adapter receives a text prompt. A provider error or incomplete answer stops the chain. Review earlier results in history. There is no automatic failover to another provider, which keeps the destination for client data explicit.

[API and limits](SPECIFICATION.md) · [Private hosting](SECURITY.md) · [Home](README.md)
