# ICM Runtime

Build AI agents and workflows from folders of Markdown instructions and memory. A guided browser setup creates portable projects you can run with different AI providers.

**Early preview · Single operator · Text workflows**

[Try the demo](#try-it-in-two-minutes) · [Run privately](#run-a-private-workspace) · [Browse examples](EXAMPLES.md) · [FAQ](FAQ.md)

## Why put an agent in a folder?

Suppose your editor wants every chapter to cite approved notes. Where should that decision live? In ICM, put it in the project's `RULES.md`. Put the writer's assignment in `stage-02/PROMPTS.md` and save approved terminology in `MEMORY.md`. Anyone reviewing the project can see what changed, and the team can keep those decisions when it switches models.

The same runtime can draft a handbook, flag invoice discrepancies or prepare a service summary. The folder defines the work. The runtime reads each assignment, calls the selected model and keeps a record for review.

```mermaid
flowchart LR
    Q[Guided interview] --> P[Project folder]
    P --> R[Private runtime]
    R --> M[Selected AI provider]
    M --> R
    R --> O[Draft for review]
```

## Explore the documentation

| I want to… | Start here |
|---|---|
| Understand the design | [Philosophy](PHILOSOPHY.md) · [Architecture and data flow](ARCHITECTURE.md) |
| Set up a project | [Onboarding Q&A](ONBOARDING.md) · [Four examples](EXAMPLES.md) · [Folder reference](FOLDER-STRUCTURE.md) |
| Operate a workspace | [Security and privacy](SECURITY.md) · [FAQ and troubleshooting](FAQ.md) |
| Evaluate or extend the software | [Implementation specification](SPECIFICATION.md) · [Roadmap](ROADMAP.md) |
| Contribute | [Contributor guide](CONTRIBUTING.md) · [Coding assistant instructions](AGENTS.md) |

## Try it in two minutes

1. Choose **Code → Download ZIP** on GitHub and extract the archive.
2. Open **index.html** in a modern browser. No installation, account or API key is required.
3. Select **Try a book example**. Change a step or add a new line.
4. Continue to **Review**, expand the generated files and download the project ZIP.

| Define the audience and deliverable | Inspect the generated assignments |
|---|---|
| [![Garden handbook interview with a workflow selected](docs/interview.png)](docs/interview.png) | [![Project review showing the first outline assignment and all three stages](docs/review.png)](docs/review.png) |

The builder works locally. Drafts disappear when you close or reload the page. Keep exported projects private. The ZIP contains your answers and memory.

| Capability | Open index.html | Run server.py |
|---|---|---|
| Interview, example and ZIP export | Yes | Interview and export |
| Provider connection and project chat | No | Yes |
| Run ordered text steps and edit memory | No | Yes |
| Daily job with browser closed | No | While server runs |

## Run a private workspace

Use Python 3.10+ with its standard library. No package installation, Docker or Codex session is needed. From the extracted directory run the following command on Linux or macOS.

```sh
python3 server.py
```

On Windows use `py -3 server.py`. Open http://127.0.0.1:8765 on the same machine. For a remote host, forward the loopback port through SSH, for example `ssh -N -L 8765:127.0.0.1:8765 user@host`. Keep the Python process running. **Do not expose this preview directly to the public internet.**

1. Sign in using the private token printed in the server terminal.
2. Pick OpenAI, Anthropic or Gemini. Enter a valid text model ID and API key for that provider. Verification sends a small billable request. Credentials are stored as plaintext in the private server data directory. Read [Security](SECURITY.md) first.
3. Complete the interview, inspect the proposed files and choose **Approve and create**. Each workspace holds one project.
4. Paste source text into **Run**. Choose **Ask in chat** for a discussion or **Run all steps** for a draft. A run can incur one paid call per work item. Review prior outputs in **Recent runs**.
5. Save only approved facts in the appropriate memory file. For daily projects, supply reusable input and explicitly enable the job. Check the time in UTC. A job can run immediately if today's time has passed.
6. To switch models, open **Connection** and verify a new provider. This clears chat and pauses the schedule. Test the new model before re-enabling it.

## What's portable?

```text
project/
├── project.json       # version, entry, order and requested time
├── brief.json         # onboarding answers
├── RULES.md
├── PROMPTS.md
├── MEMORY.md
├── stage-01/
│   ├── RULES.md
│   ├── PROMPTS.md
│   └── MEMORY.md
└── stage-02/          # same three files
```

To use an offline export, start with a new private data directory, connect the provider, then stop the server before creating a project. Inspect your own ZIP, extract its single project directory directly under the data directory and restart. Check that `project/project.json` exists. Only load files you trust. Keep backups before editing. To change instructions, stop the server, edit the Markdown and restart. Changing brief.json alone does not regenerate instructions.

| Setting | Default |
|---|---|
| ICM_HOME | ~/.icm-runtime outside the source directory |
| ICM_PORT | 8765 on loopback |
| ICM_ADMIN_TOKEN | Random token at each startup. Use a long random secret for unattended startup. |
| ICM_HTTPS | Set to 1 only for HTTPS termination to require secure cookies |

Keep one process per data directory. Use different private directories, OS accounts and ports for separate clients. Back up private data before replacing the application files.

## Scope and development

The three project types use sequential execution. An agent uses ordered skills and a team uses ordered role handoffs. File uploads, external actions, dynamic delegation, durable job queues and managed multi-user hosting are future work. The provider adapters support specific text APIs. Output quality and model compatibility vary. No provider account was used in automated tests.

Run `python3 -m unittest -v` for offline runtime tests. The builder, templates and ZIP writer are self-contained in index.html. The HTTP interface, scheduler, storage and provider adapters are in server.py. See the specification for verification steps and extension boundaries.

For feedback, include the platform, steps and a fictional example. Never attach client projects or credentials to an issue.
