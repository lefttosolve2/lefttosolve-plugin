# The Left to Solve connector

Address: `https://lefttosolve.com/mcp/catalogue` (streamable HTTP, no sign-in)

It lets Claude search and read the [Left to Solve](https://lefttosolve.com) catalogue of open problems, mostly mathematics
stated in Lean, and follow the proofs that people sent. Every tool only reads.

## Add it

https://claude.ai/customize/connectors, **Add**, **Add custom connector**, paste the address, **No sign-in**, **Add**. You need
no Left to Solve account.

## Ask

- "Which open problems in number theory are free to work on at Left to Solve? Show me five."
- "Show me the Lean statement of oeis-a177356 on Left to Solve, and sum up what others already tried."
- "I have 45 minutes. Pick two easier open problems for me on Left to Solve."
- "The Left to Solve checker refused my file with `lint: forbidden: 'sorry'`. What does it mean?"
- "How long is the Left to Solve proof queue right now?"

## What it does not do

It reserves, changes and publishes nothing, and it sends no proof. You do that yourself, on GitHub, from your own account: the
[plugin](plugins/lefttosolve-contribute/README.md) explains how.

## If something goes wrong

- **"Too many calls":** calls are limited per network address, and people who use the same app can share one. Wait a minute.
- **`temporarily_unavailable`:** the answer says how many seconds to wait.
- **`not_found` for a handle:** nobody with that handle has sent anything yet, or it is misspelled.
- Anything else: [open an issue](https://github.com/lefttosolve2/lefttosolve-plugin/issues) (public, so no personal details).

[Privacy](https://lefttosolve.com/privacy) · [Terms](https://lefttosolve.com/terms) ·
[Report a security problem](https://lefttosolve.com/.well-known/security.txt)

An independent project, not made or endorsed by Anthropic.
