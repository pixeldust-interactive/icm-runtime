# Frequently asked questions

### Do I need to install anything?

Open the extracted index.html in a browser to design and export projects. Model calls need a running server and provider access. The reference server uses Python 3.10+ and its standard library.

### Can I use GitHub Pages or ordinary web hosting?

Static hosting can serve the builder. A host needs a running Python process and private persistent storage for this server. Keep the preview on loopback and use a secure tunnel. Never upload a private workspace to a public web root.

### Can I close the browser?

Download offline drafts first. In server mode the approved project stays on disk and enabled daily work can continue while the server runs. Unsaved form edits can be lost.

### Does connecting a provider cost money?

Verification sends one small request. Each chat question sends one request. A successful three-step run sends three requests. Providers charge according to their own terms, model and token use. Repeated source text and handoffs can add cost. Set provider-side limits where available.

### Can I switch providers without losing memory?

Yes. Reconnect from **Connection**. This retains project files, clears chat and pauses the schedule. Review the destination's data policies and test output before resuming. Different models handle instructions differently.

### Does the model remember every conversation?

Chat keeps the last four exchanges during the running session. The operator saves durable memory explicitly. Run history is stored separately. Exported ZIPs include approved memory and the interview brief, so share them carefully.

### What is the difference between Agent, Team and Workflow?

The labels help describe the work. They generate skill, agent and stage folders respectively. All use ordered calls to the same selected model. Team roles have no separate credentials or access controls.

### Why is Run disabled?

A local file opens in design mode. Start server.py, open the printed HTTP address, sign in, verify the provider and create or load a project. If the address shows design mode, check that the server is reachable at the same origin and serves /api/status.

### Why did my daily job run immediately or skip a day?

The first eligible check after the UTC time can run immediately. The server records one attempt per UTC date. Downtime across an entire date skips that day. Check the enabled status, UTC date, server availability and recent runs. A failed attempt still counts.

### Can it read my inbox, send invoices or publish books?

The preview processes supplied text. The integrations answer records a request for future work. Publishing and other external actions require separate tools. A reviewer named in a prompt does not create a technical approval gate.

### How do I move or back up a project?

Export a ZIP for the portable files. Follow [the folder guide](FOLDER-STRUCTURE.md) to load it. For full recovery, pause scheduling, stop the process and protect an encrypted copy of the entire private directory, including credentials and history. Test restoration with scheduling disabled.

### Can anyone edit the public repository?

Anyone can read it and propose a change. Direct updates require write permission and remain subject to repository rules. Treat issues and pull requests as public. See [contribution guidance](CONTRIBUTING.md).

[Security](SECURITY.md) · [Home](README.md)
