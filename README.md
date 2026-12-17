# KM Skills

A curated collection of reusable AI-agent skills for collaboration, planning, decision-making, and technical work.

## Categories

Skills are organized as `skills/<category>/<skill>/SKILL.md`. Each `SKILL.md` contains metadata and instructions following the [Agent Skills specification](https://agentskills.io/specification).

### Collaboration

| Skill | Focus |
| --- | --- |
| [`general-collaboration`](skills/collaboration/general-collaboration/SKILL.md) | Clarify problems and reason through open-ended work |
| [`grill-me`](skills/collaboration/grill-me/SKILL.md) | Stress-test an idea through a focused, one-question-at-a-time interview |

### Notion

| Skill | Focus |
| --- | --- |
| [`notion-ai-collab-setup`](skills/notion/notion-ai-collab-setup/SKILL.md) | Set up a Notion hub for AI-shared memories, tasks, and skills |

### Planning

| Skill | Focus |
| --- | --- |
| [`execution-planning`](skills/planning/execution-planning/SKILL.md) | Turn chosen goals into practical milestones and next actions |
| [`large-projects`](skills/planning/large-projects/SKILL.md) | Structure complex and multi-stage projects |
| [`strategic-thinking`](skills/planning/strategic-thinking/SKILL.md) | Evaluate options, tradeoffs, and longer-term direction |

### Technical

| Skill | Focus |
| --- | --- |
| [`technical-debugging`](skills/technical/technical-debugging/SKILL.md) | Diagnose and resolve technical problems |
| [`technical-teaching`](skills/technical/technical-teaching/SKILL.md) | Explain technical concepts and build understanding |

## Install

After the skills are available on GitHub, users can install them with the community `skills` CLI. It requires Node.js 22.20 or later.

```shell
# Browse the available skills
npx skills add kareemaboueid/km-skills --list

# Choose skills and supported agents interactively
npx skills add kareemaboueid/km-skills

# Install one skill
npx skills add kareemaboueid/km-skills --skill technical-debugging
```

By default, the CLI installs into the current project; use `-g` for a global install. Its standard `skills/` discovery supports this category-based layout. See the [CLI documentation](https://github.com/vercel-labs/skills#install-a-skill) for supported agents and options.

## Validate

Requires Python 3.11 or later:

```shell
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
```

## Versioning

Each skill records its version in `metadata.version` in its `SKILL.md` frontmatter. The Agent Skills specification rejects a top-level `version` field, so the version lives under `metadata`:

```yaml
metadata:
  version: "1"
```

Raise it whenever a skill's instructions change, and keep it equal to the version recorded wherever the skill is installed or catalogued.

## Project scope

See [SCOPE.md](SCOPE.md) for the project's purpose and boundaries.

## License

This project is licensed under the [MIT License](LICENSE).
