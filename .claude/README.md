# Claude Code configuration

Project configuration for Claude Code. `.claude/commands/` holds project slash commands: each file is a prompt template and the file name is the command name (so this README lives one level up). They follow the rules in `AGENTS.md`.

| Command | Purpose |
|---|---|
| `/new-item` | Draft a new Body of Knowledge item with concepts, prerequisites and crosswalk rows |
| `/review-item` | Review an item against the writing guide and suggest improvements |
| `/map-programme` | Help a programme team create or update its mapping and explain the report |
| `/check` | Run all checks and fix what can be fixed safely |
| `/sync-agent-docs` | Bring `AGENTS.md` and area READMEs up to date after structural changes |
