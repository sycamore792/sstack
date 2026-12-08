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

## Skills

| Skill | Use it when |
| --- | --- |
| [`/converge`](skills/converge/SKILL.md) | A session has sprawled and you can no longer say what the main line is, what is decided and what is still open. It maps the topic tree, marks where each branch stands, gets conclusions that exist only in the chat into files, and names one next step. Runs only when you type `/converge`. |

Skills are written in English and reply in your language.

## Adding a skill

1. Write `skills/<name>/SKILL.md` in English. Its front matter needs at least `name` and `description`.
2. Run `./install.sh` to link it on this machine.
3. Run `claude plugin validate --strict .` to check it.
4. When the plugin changes for the people who install it, bump `version` in `.claude-plugin/plugin.json`.
5. Update both [README.md](README.md) and [README.zh-CN.md](README.zh-CN.md).

## License

[MIT](LICENSE)
