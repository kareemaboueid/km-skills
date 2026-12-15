# Repository Configs for `km-skills`

Research date: 2026-12-15

## Current snapshot

`km-skills` is a documentation-first collection with eight skills stored as `skills/<category>/<skill>/SKILL.md`, plus lightweight validation tooling. The repository includes `.editorconfig`, `.gitattributes`, `.gitignore`, `README.md`, `SCOPE.md`, `LICENSE`, a pinned validator, and a GitHub Actions workflow. `CONTRIBUTING.md` is intentionally deferred.

The GitHub search covered agent-skill repositories and inspected first-party examples from the Agent Skills specification project, Anthropic, Vercel, and Addy Osmani's agent-skills repository. Recommendations below are based on their repository files and official documentation, not on popularity alone.

## Implemented recommendations

### `.gitattributes`

The repository uses this version-controlled line-ending policy:

```gitattributes
* text=auto eol=lf
```

This complements `.editorconfig`: Git documents that `text` normalizes text files in the index and `eol` controls working-tree line endings. Git had warned that LF files might be converted to CRLF. Addy Osmani's skills repository uses the same rule.

Sources: [Git `gitattributes` documentation](https://git-scm.com/docs/gitattributes), [example `.gitattributes`](https://github.com/addyosmani/agent-skills/blob/main/.gitattributes).

### `.github/workflows/validate-skills.yml`

The GitHub Actions workflow validates skills on pushes and pull requests. The [Agent Skills specification](https://agentskills.io/specification) defines frontmatter requirements and naming constraints, including matching the skill `name` to its parent directory. It recommends validating with [`skills-ref validate`](https://github.com/agentskills/agentskills/tree/main/skills-ref).

The project pins the reference validator to a commit and wraps it to check every skill in the category-based layout. The `skills-ref` README says it is for demonstration, not production; replace it with a maintained project-owned validator if validation becomes a critical release control. The workflow is read-only (`contents: read`), following GitHub's least-privilege guidance.

Sources: [Agent Skills specification](https://agentskills.io/specification), [`skills-ref` README](https://github.com/agentskills/agentskills/blob/main/skills-ref/README.md), [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [GitHub Actions secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use).

### `.gitignore`

The current ignore list covers common OS/editor artifacts and the local Python validation environment/cache. Add other entries only when the project starts generating those files. Addy Osmani's repository demonstrates tailoring ignores to the tools it actually uses.

Source: [example `.gitignore`](https://github.com/addyosmani/agent-skills/blob/main/.gitignore).

## Important repository files (not configuration)

- **`README.md`** — now explains the skill collection and GitHub-based installation.
- **`LICENSE`** — the repository now uses the owner-selected MIT license. GitHub recommends a license, README, and contribution guidance for public repositories.
- **`CONTRIBUTING.md`** — useful if accepting outside contributions; deferred for now.

Sources: [GitHub community profiles](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories), [GitHub: adding a license](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-license-to-a-repository), [example contribution guide](https://github.com/addyosmani/agent-skills/blob/main/CONTRIBUTING.md).

## Add conditionally

- **`AGENTS.md`** — useful if coding agents will edit this repository; keep it about repository maintenance and validation, separate from the user-facing skill instructions.
- **`.github/ISSUE_TEMPLATE/` and a pull-request template** — useful once you invite outside contributions. GitHub recognizes these locations and validates the expected template metadata.
- **`SECURITY.md` / `CODE_OF_CONDUCT.md`** — consider if the project grows an external contributor community or adds executable tools that need a disclosure policy.
- **Platform manifests** — Anthropic's skills repository has `.claude-plugin/marketplace.json`; Vercel's has `skills.sh.json`. Add one only when intentionally packaging for that platform. These are distribution-specific, not required by the general Agent Skills format.
- **`package.json` or `pyproject.toml`** — add a package manifest if the tooling grows and needs richer dependency, command, or packaging management. The current Python validator's development dependencies are declared in `requirements-dev.txt`; no JavaScript package manifest is needed for GitHub-based skill installs.

Sources: [Anthropic marketplace manifest](https://github.com/anthropics/skills/blob/main/.claude-plugin/marketplace.json), [Vercel skills catalog](https://github.com/vercel-labs/agent-skills/blob/main/skills.sh.json), [Vercel `package.json`](https://github.com/vercel-labs/agent-skills/blob/main/package.json).

## Distribution with the `skills` CLI

The [Vercel `skills` CLI](https://github.com/vercel-labs/skills) installs skills directly from a public GitHub repository; users do not need this repository to be an npm package. It supports listing available skills, selecting specific skills and agents, project or global installation, and lockfile-based restore/update flows. The CLI requires Node.js 22.20 or later.

Its discovery documentation explicitly supports a category layout under `skills/`, including `skills/<category>/<name>/SKILL.md`, so this repository's structure is discovered without a custom manifest. `skills.sh.json` is only needed if skills live outside the standard discovery locations.

Sources: [CLI README and install examples](https://github.com/vercel-labs/skills#install-a-skill), [CLI skill-discovery rules](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md#skill-discovery), [CLI commands and options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add).
