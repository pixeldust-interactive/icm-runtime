# Security and data handling

This preview assumes one trusted operator using a private machine. Keep the server on loopback. Use a secure tunnel for remote access. Python's built-in HTTP server is intended for private evaluation. Public hosting needs a hardened service, individual authentication, access controls, secret management and operational monitoring.

- Serve only index.html on static hosting. Never host a directory containing client files. The offline builder needs no API key.
- Keep ICM_HOME private and outside all repositories and web roots. On POSIX use mode 700. On Windows restrict the folder ACL to the service account. Use encrypted storage and encrypted backups. The server writes the provider key in plaintext to connection.json. Protect console logs containing the startup token.
- Only enter credentials on a trusted local connection or secure tunnel. The provider receives the verification prompt. Runs send project rules, prompts, root and current step memory, source input and the previous handoff. Chat sends root context and up to four earlier exchanges. Provider retention policies apply.
- Stored runs can reproduce sensitive input. Outputs and daily input remain on disk until removed. Stop the server before archiving or deleting private records. Restart invalidates sessions and clears chat. Rotate compromised keys with the provider and reconnect.
- Use trusted projects only. Inspect paths and content before extracting archives. Reject links, absolute paths and traversal. Review model output independently. Inputs can contain misleading instructions. The runtime offers no shell, publish, email or payment actions to the model.
- Report sensitive defects privately to the maintainer through GitHub private vulnerability reporting if available. Otherwise request a private contact channel without posting exploit details or user data.
