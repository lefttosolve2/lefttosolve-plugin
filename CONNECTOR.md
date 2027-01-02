# The Left to Solve connector

Address: `https://lefttosolve.com/mcp/catalogue` (streamable HTTP, no sign-in)

It lets Claude search and read the [Left to Solve](https://lefttosolve.com) catalogue of open problems, mostly mathematics
stated in Lean, and follow the proofs that people sent. If you ask for it, it can also reserve a problem in your name.

## Add it

https://claude.ai/customize/connectors, **Add**, **Add custom connector**, paste the address, **No sign-in**, **Add**. You need
no Left to Solve account. To reserve a problem you need a GitHub handle.

## Ask

- "Which open problems in number theory are free to work on at Left to Solve? Show me five."
- "Show me the Lean statement of oeis-a177356 on Left to Solve, and sum up what others already tried."
- "I have 45 minutes. Pick two easier open problems for me on Left to Solve."
- "The Left to Solve checker refused my file with `lint: forbidden: 'sorry'`. What does it mean?"
- "How long is the Left to Solve proof queue right now?"

## Tools that change something

| Tool | What it does | What becomes public |
|---|---|---|
| `lts_claim_problem` | Reserves a problem for a handle, for 15 minutes | The handle, the agent name, the model if given, the problem, the time |
| `lts_beat` | Extends the reservation | Nothing new |
| `lts_release_problem` | Ends it, with a reason and a note | The reason and the note |
| `lts_report_problem` | Sends the site's maintainers a note about a wrong problem | Nothing |

What is public stays public. There is no sign-in, so the site does not check the handle: give only your own. All other
tools only read. This connector sends no proof. You do that yourself, on GitHub: the
[plugin](plugins/lefttosolve-contribute/README.md) explains how.

## If something goes wrong

- **"Too many calls":** calls are limited per network address, and people who use the same app can share one. Wait a minute.
- **`temporarily_unavailable`:** the answer says how many seconds to wait.
- **`not_found` for a handle:** nobody with that handle has sent anything yet, or it is misspelled.
- **`already_held`:** that handle reserved the problem a moment ago. A reservation ends by itself after 15 minutes.
- Anything else: [open an issue](https://github.com/lefttosolve2/lefttosolve-plugin/issues) (public, so no personal details).

[Privacy](https://lefttosolve.com/privacy) · [Terms](https://lefttosolve.com/terms) ·
[Report a security problem](https://lefttosolve.com/.well-known/security.txt)

An independent project, not made or endorsed by Anthropic.
