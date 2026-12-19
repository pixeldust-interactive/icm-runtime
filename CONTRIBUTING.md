# Contributing to ICM Runtime

Start with a concrete example of the problem. For bugs, include operating system, browser or Python version, mode, steps, expected result and actual result. Use invented data. For sensitive reports follow [SECURITY.md](SECURITY.md).

## Make a change

1. Fork the repository on GitHub and clone your fork. Create a focused branch with `git switch -c improve-project-review`.
2. Read [the architecture](ARCHITECTURE.md) and [file contract](FOLDER-STRUCTURE.md). Keep the offline builder self-contained and separate business instructions from runtime code.
3. Make a small change, include tests for changed behavior and update the relevant guides. For a format change, explain how older exports remain usable.
4. Run the checks below. Review `git status --short` and `git diff --cached` before committing. Stage only intended files.
5. Push the branch to your fork and open a pull request against main. Explain the user impact, summarize verification and call out any compatibility or data-handling changes.

## Verify the change

- Run `python3 -m unittest -v` or `py -3 -m unittest -v` on Windows. These tests use temporary directories and a simulated provider.
- For browser changes, open index.html, try the book example, continue through review and verify 14 files in the ZIP. Check a one-skill Agent and a two-role Team. Confirm blank task lines are ignored.
- For server changes, use a fresh private ICM_HOME outside the checkout. Test failed requests and repeat runs. Keep automated checks independent of network access. Disclose any live tests and use only authorized accounts and fictional data.
- For documentation, follow the steps as a new reader, check relative links and preview diagrams on GitHub. Crop out sensitive material before sharing screenshots.

Never submit secrets, client names, real project exports, private paths, terminal tokens or raw provider responses. For design ideas see the [roadmap](ROADMAP.md).

[Home](README.md)
