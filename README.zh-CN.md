# sstack

[English](README.md) | 简体中文

sycamore 的个人 agent skill 集。参照 [pstack](https://github.com/cursor/plugins/tree/main/pstack)：把自己反复用到的工作方式写成 skill，在 Claude Code 和 Codex 里复用。

## 安装

### 自己的电脑：软链接

```bash
git clone https://github.com/sycamore792/sstack.git
cd sstack && ./install.sh
```

`install.sh` 把 `skills/` 下的每个 skill 软链到 `~/.claude/skills/`，装了 Codex 时也链到 `~/.codex/skills/`。在仓库里改 skill 立即生效，命令不带前缀，比如 `/converge`。同名位置已经是一个真实目录时跳过，不覆盖。

### 作为 Claude Code 插件

```text
/plugin marketplace add sycamore792/sstack
/plugin install sstack@sstack
```

插件方式安装的命令带前缀，比如 `/sstack:converge`。同一台机器上两种方式只用一种，否则同一个 skill 会出现两次。

## Skills

| skill | 什么时候用 |
| --- | --- |
| [`/converge`](skills/converge/SKILL.md) | 一个会话聊散了，说不清主线、哪些定了、哪些还悬着。它画出话题树，标出每个分支停在哪里，把只在对话里的结论落到文件，只给一个下一步。只由你输入 `/converge` 触发。 |

skill 用英文写，按你使用的语言回复。

## 新增 skill

1. 用英文写 `skills/<名字>/SKILL.md`，开头的元信息至少有 `name` 和 `description`。
2. 运行 `./install.sh`，链接到本机。
3. 运行 `claude plugin validate --strict .` 检查。
4. 插件对安装者的行为变了，就提升 `.claude-plugin/plugin.json` 里的 `version`。
5. 同步更新 [README.md](README.md) 和 [README.zh-CN.md](README.zh-CN.md)。

## 许可

[MIT](LICENSE)
