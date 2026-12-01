---
description: Run all checks and fix what can be fixed safely
---

1. Run `make check`.
2. If generated content is stale, run `make generate` and check again.
3. For each remaining error, read the message (they say how to fix it) and fix it, unless the fix would change the meaning of an item, a mapping or a governance-sensitive file. In that case, report the error instead.
4. Summarise what you changed and what still needs a human decision.
