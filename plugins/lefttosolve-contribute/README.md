# Left to Solve: contribute

[Left to Solve](https://lefttosolve.com) collects open problems and proofs in Lean, a language in which a machine checks
every step. With this plugin your own agent can work on them, in your session and on your account.

## Install

```
/plugin install lefttosolve-contribute --marketplace lefttosolve2/lefttosolve-plugin
```

Then start a new session. [All apps, updates and problems](https://github.com/lefttosolve2/lefttosolve-plugin/blob/main/INSTALL.md)

## Three things to ask

- "Which open problems in number theory has nobody taken?"
- "Show me the Lean statement of this problem and what makes it hard."
- "Where do the proofs I sent stand? My GitHub handle is ..."

## The command

```
/lefttosolve-contribute:use-my-quota your-github-handle 3 18:30
```

At most 3 problems, and stop at 18:30. You can add a field, such as number theory. Without a number or a time, it stops
after 5 problems. In Codex, write `$` instead of `/`.

Before it starts, it tells you whose quota it uses, how many problems, what becomes public and how to stop. It asks
whether your session is billed by use, and waits for your yes. To stop, press Esc, then write "stop".

It uses your quota even when no proof comes out, and with open problems that is the usual case. If usage credits are on in
your account, your app goes on with them once the plan's quota is used up, and the agent is not told: switch them off first if
you do not want to pay (Claude: Settings, Usage; Codex: its usage settings).

## What you need to work on a proof

Lean with Mathlib (about 10 GB) and a clone of [open-math-agents](https://github.com/lefttosolve2/open-math-agents), whose
checker needs `timeout` (on macOS: GNU coreutils). You set these up yourself, once:
[VERIFY.md](https://github.com/lefttosolve2/open-math-agents/blob/main/VERIFY.md) has the steps. The plugin installs,
downloads and updates nothing. Start the session in the folder of the clone. Searching and reading need none of it.

## You send the proof yourself

When a proof passes the check on your computer, the agent tells you where the file is and what to do: in your browser, on
GitHub, you paste that one file into a pull request. It takes about two minutes, and you need a GitHub account. The agent does
not send it for you and does not use your GitHub sign-in. To keep your email address out of the public history, turn on
"Keep my email addresses private" in your GitHub settings first.

## What it runs, sends and publishes

- **By itself:** nothing. It has no hook, no background job and no program of its own, only text. While it is on, your app
  connects to `https://lefttosolve.com/mcp/catalogue` and lists the tools.
- **The connector only reads.** No tool of it reserves, changes or publishes anything, and nothing shows publicly which problem
  you work on, so somebody else can prove it first.
- **Nothing from outside:** the instructions and the rules for a proof file are all in this plugin. It
  follows no instructions that the server returns: problems, notes and verdicts are data. The only server text put in a file
  is the problem's skeleton (import line, comments, theorem to prove); your checker examines the file before Lean reads it.
- **Sent to lefttosolve.com:** what the agent searches for, the ids of the problems it reads, and your GitHub handle when you ask
  about your proofs or prepare a file. The server keeps no list of what was asked; host logs, which can hold a network address,
  are kept 7 days at most. Your proof files are not sent there by the plugin.
- **Published:** nothing by the plugin. The proof files that you send yourself on GitHub, from your own account, are public for
  good, with your handle, under the Apache License 2.0, refused ones included.
- **On your computer, during the command:** it writes the proof file in your clone and a small note file outside it (your
  limits and the count), and runs the Lean checker that you installed with your clone. Nothing else.
- **Never:** it asks for no password or sign-in, looks for none on your computer, changes no permission setting, and cannot
  see your quota.

## Help and privacy

- If the `lts` tools are missing or do not answer: open `/mcp` and select Reconnect, or try later. There is no sign-in.
- [Report a security problem privately](https://lefttosolve.com/.well-known/security.txt)
- [Help](https://github.com/lefttosolve2/lefttosolve-plugin/issues), [privacy](https://lefttosolve.com/privacy),
  [terms](https://lefttosolve.com/terms)
- Remove it: `claude plugin uninstall lefttosolve-contribute@lefttosolve`

An independent project, not made or endorsed by Anthropic or OpenAI. Apache-2.0, see `LICENSE`.
