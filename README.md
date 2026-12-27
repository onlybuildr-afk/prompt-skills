# prompt-skills

Two agent skills for better prompts. They are plain Markdown, so any coding agent that reads instructions can use them. The Claude Code layout is the one this repo is built for; the other agents are untested.

| Skill | What it does |
|---|---|
| [prompt-optimiser](skills/prompt-optimiser/SKILL.md) | Turns a rough or short request into a clear brief (goal, context, limits, done when), then does the work from it. |
| [prompt-debate](skills/prompt-debate/SKILL.md) | Two advocates each write a full prompt and argue for it. A judge scores both, picks the stronger one, and only the winner is sent to the generator. |

## Install

### With pip, straight from GitHub (works now)

```bash
pip install git+https://github.com/onlybuildr-afk/prompt-skills.git
prompt-skills install
```

This copies both skills into `~/.claude/skills/`. To use another skills folder, run `prompt-skills install --dir <folder>`. To replace skills you already have, add `--force`. Run `prompt-skills list` to see the bundled skills.

Once the package is on PyPI, `pip install prompt-skills` will work the same way.

### Claude Code, by copying the folders

Copy the skill folders into your skills directory:

- all projects: `~/.claude/skills/`
- one project: `.claude/skills/` inside the project

PowerShell (Windows):

```powershell
git clone https://github.com/onlybuildr-afk/prompt-skills.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse prompt-skills\skills\prompt-optimiser "$HOME\.claude\skills\"
Copy-Item -Recurse prompt-skills\skills\prompt-debate "$HOME\.claude\skills\"
```

Bash (macOS or Linux):

```bash
git clone https://github.com/onlybuildr-afk/prompt-skills.git
mkdir -p ~/.claude/skills
cp -r prompt-skills/skills/prompt-optimiser prompt-skills/skills/prompt-debate ~/.claude/skills/
```

If a new skill does not show up, start a new session.

### Codex, Cursor, Antigravity and other agents

These tools keep their skill and rule files in their own places, and those places change between versions. Check the current docs for your tool, then do one of these:

- copy the `SKILL.md` file into that location, or
- add a line to your project's `AGENTS.md` (read by Codex and other tools) that points at the file or pastes its text.

For Cursor, paste the text into a rule file under `.cursor/rules/`.

## Licence

MIT. See [LICENSE](LICENSE).
