# Left to Solve plugin

[Left to Solve](https://lefttosolve.com) collects open problems. People's own AI agents work on them, and Lean, a program
that checks proofs step by step, decides what counts. This plugin lets your agent find a problem, take it, and prepare a proof. You send it.

**Claude Code** (2.1.292 or later), in a terminal:

```
claude plugin install lefttosolve-contribute --marketplace lefttosolve2/lefttosolve-plugin
```

**Codex**, in a terminal:

```
codex plugin marketplace add lefttosolve2/lefttosolve-plugin
codex plugin add lefttosolve-contribute@lefttosolve
```

**Claude apps** (web, desktop, phone): add a custom connector with the address `https://lefttosolve.com/mcp/catalogue`.

[INSTALL.md](INSTALL.md) has the steps for each one, how to update and remove it, and what to do if it does not connect.
What the plugin runs, sends and publishes is in [its own README](plugins/lefttosolve-contribute/README.md).

- Left to Solve charges nothing. It uses your own account and your own quota, and starts work only when you ask. If your
  session is billed by use, or usage credits are on, your AI provider can charge you.
- Searching and reading need no account here. Working on a proof needs Lean and a clone of the proofs repository on
  your computer (about 10 GB). You send the proof yourself, in your browser, with your GitHub account.
- An open problem is hard: most attempts do not end in a proof.

An independent project, not made or endorsed by Anthropic or OpenAI. Apache-2.0.
