# sstack

English | [简体中文](README.zh-CN.md)

sycamore's personal stack of agent skills. Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack): the ways I work, written down as skills so Claude Code and Codex can use them again and again.

## Install

### On your own machine: symlinks

```bash
git clone https://github.com/sycamore792/sstack.git
cd sstack && ./install.sh
```

`install.sh` links every skill under `skills/` into `~/.claude/skills/`, and into `~/.codex/skills/` when Codex is installed. Edits in the repository take effect at once, and commands carry no prefix: `/converge`. A real directory already at a skill's place is left alone.

### As a Claude Code plugin

```text
/plugin marketplace add sycamore792/sstack
/plugin install sstack@sstack
```

Commands from the plugin carry its prefix: `/sstack:converge`. Use one way per machine, or each skill shows up twice.

### As a Codex plugin

```bash
codex plugin marketplace add sycamore792/sstack
codex plugin add sstack@sstack
```

Codex reads the same manifests as Claude Code. `install.sh` already covers Codex on a machine where you cloned the repository, so use the plugin only where you did not. In Codex, type `$` and pick `sstack:converge`.

## Update

### Symlinks

```bash
cd sstack && git pull && ./install.sh
```

Edited skills need only the `git pull`. `./install.sh` links skills that were added and removes links to skills that were deleted.

### Claude Code plugin

```bash
claude plugin update sstack@sstack
```

Restart Claude Code to load the new version. Claude Code leaves auto-update off for third-party marketplaces; to turn it on, run `/plugin`, open **Marketplaces**, select `sstack` and enable auto-update.

### Codex plugin

```bash
codex plugin marketplace upgrade
```

This pulls the marketplace and moves the installed plugin to the new version. New Codex sessions use it.

## Skills

| Skill | Use it when |
| --- | --- |
| [`/converge`](skills/converge/SKILL.md) | A session has sprawled and you can no longer say what the main line is, what is decided and what is still open. It renders a two-part page: the conversation in chat order, phase by phase, settling into small topics; then the blocks of change those topics settle into, with their dependencies and who decided each one. Then it gets conclusions that exist only in the chat into files and names one next step. Run it yourself, or say yes when the agent offers it. The page is a single HTML file; nothing needs installing. |
| [`/whereiam`](skills/whereiam/SKILL.md) | You come back to a session that sat idle while you worked elsewhere, and no longer know what it was doing. It briefs you in a one-screen panel drawn like a terminal UI: what the session is for, a progress bar, the trail of the session with where you are on it, where it stopped (quoting any question it left you), what is done and open with the evidence, what changed while you were away, what is waiting on you, and one next step. It re-checks git, PRs and background work before reporting them, and changes nothing. |

Skills are written in English and reply in your language.

## Adding a skill

1. Write `skills/<name>/SKILL.md` in English. Its front matter needs at least `name` and `description`. A skill that should run only when invoked sets `disable-model-invocation: true` for Claude Code and `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex.
2. Run `./install.sh` to link it on this machine.
3. Run `claude plugin validate --strict .` to check it.
4. When the plugin changes for the people who install it, bump `version` in `.claude-plugin/plugin.json`.
5. Update both [README.md](README.md) and [README.zh-CN.md](README.zh-CN.md).

## License

[MIT](LICENSE)
