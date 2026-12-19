# Create a project by hand

Use plain UTF-8 files with the exact case shown. This minimal **Agent** project has one skill and eight files. You can also download a project from the browser and edit its contents.

```text
project/
├── project.json
├── brief.json
├── RULES.md
├── PROMPTS.md
├── MEMORY.md
└── skill-01/
    ├── RULES.md
    ├── PROMPTS.md
    └── MEMORY.md
```

## 1. Set the order in project.json

```json
{
  "version": 1,
  "name": "Returns desk",
  "kind": "Agent",
  "entry": "RULES.md",
  "order": ["skill-01"],
  "dailyUTC": null,
  "enabled": false
}
```

| kind | First two folder names | Typical use |
|---|---|---|
| Agent | skill-01, skill-02 | One assistant with ordered tasks |
| Workflow | stage-01, stage-02 | Repeatable production steps |
| Team | agent-01, agent-02 | Named roles handing off text |

Use 1–20 consecutive IDs starting at 01. Keep one level beneath the root. For daily projects set dailyUTC to a string such as "14:30". Keep enabled false. Enable the job separately in the private workspace.

## 2. Record the interview in brief.json

```json
{
  "name": "Returns desk",
  "kind": "Agent",
  "goal": "Help a support representative draft a reply.",
  "inputs": "Policy and request",
  "output": "Draft and supporting clause",
  "tasks": "Compare the request to the supplied policy.",
  "rules": "Make no refund commitments.",
  "quality": "Quote the relevant clause or flag missing evidence.",
  "memory": "Approved wording only",
  "approval": "Support lead",
  "tools": "",
  "schedule": "Manual",
  "time": ""
}
```

The brief preserves intent. The runtime reads the Markdown for instructions. Editing the brief alone leaves execution unchanged.

## 3. Write the six Markdown files

Copy the text in the second column into the named file. Headings and lists are optional.

| File | Complete example content |
|---|---|
| RULES.md | Make no refund commitments. Use only the supplied policy. The support lead reviews the draft. |
| PROMPTS.md | Help a support representative respond to the supplied request. Return a draft and supporting clause. |
| MEMORY.md | Approved wording only. Use “return request” throughout. |
| skill-01/RULES.md | Quote a clause verbatim. Flag missing evidence. |
| skill-01/PROMPTS.md | Compare the request to the policy. Draft two sentences and put the evidence on a separate line. |
| skill-01/MEMORY.md | # Approved skill memory |

## 4. Load and check

1. Follow the [private workspace instructions](README.md#run-a-private-workspace) with a fresh ICM_HOME. Connect the provider and stop the server before creating a project in the browser.
2. Copy the trusted project directory into ICM_HOME. Verify the path ends with project/project.json. Keep connection.json outside project/. Avoid links and extra nesting.
3. Restart, sign in and run with “Policy — Unopened items may be returned within 14 days. Request — My unopened order arrived 8 days ago.”
4. Check the draft quotes the clause and makes no financial commitment. Remove the policy and repeat. The draft should flag missing evidence.

## 5. Change the structure safely

Pause daily work, stop the server and back up the directory. To add a second skill, create skill-02 with all three Markdown files, append its ID to order, and revise the first prompt to carry evidence forward. Update the brief and root instructions for consistency. If moving a role, move its memory with it. Test before reactivating.

[Interview guide](ONBOARDING.md) · [Troubleshooting](FAQ.md) · [Home](README.md)
