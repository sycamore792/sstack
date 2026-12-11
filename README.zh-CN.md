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

### 作为 Codex 插件

```bash
codex plugin marketplace add sycamore792/sstack
codex plugin add sstack@sstack
```

Codex 读的是和 Claude Code 同一套清单。克隆了仓库的电脑上，`install.sh` 已经顾及 Codex，只在没克隆的电脑上用插件方式。在 Codex 里输入 `$`，选 `sstack:converge`。

## 更新

### 软链接

```bash
cd sstack && git pull && ./install.sh
```

只是改了已有的 skill，`git pull` 就够了。`./install.sh` 会为新增的 skill 建链接，并删掉指向已删除 skill 的链接。

### Claude Code 插件

```bash
claude plugin update sstack@sstack
```

重启 Claude Code 后加载新版本。第三方插件市场默认不自动更新；要打开的话，运行 `/plugin`，进入 **Marketplaces**，选中 `sstack`，开启自动更新。

### Codex 插件

```bash
codex plugin marketplace upgrade
```

它会拉取插件市场，并把已安装的插件切到新版本。之后新开的 Codex 会话就用新版本。

## Skills

| skill | 什么时候用 |
| --- | --- |
| [`/converge`](skills/converge/SKILL.md) | 一个会话聊散了，说不清主线、哪些定了、哪些还悬着。它生成一个两部分的页面：前半按聊天顺序分阶段，每个阶段收敛成几个小话题；后半是这些话题落成的几块改动，带依赖关系，并标出每条依赖是谁定的。然后把只在对话里的结论落到文件，只给一个下一步。可以自己调用，也可以在 agent 提议时同意。页面是单个 HTML 文件，不需要安装任何东西。 |
| [`/whereiam`](skills/whereiam/SKILL.md) | 一个会话静止了很久，你在别处忙完回来，已经想不起它在干什么。它用一个终端界面风格的单屏面板告诉你：这个会话是做什么的、进度条、会话走过的路径和你现在的位置、停在哪（它最后问过你的问题会原样引出来）、哪些做完了哪些还悬着（附证据）、你离开期间变了什么、什么在等你，以及一个下一步。汇报前会重新检查 git、PR 和后台任务的状态，全程不改任何东西。 |

skill 用英文写，按你使用的语言回复。

## 新增 skill

1. 用英文写 `skills/<名字>/SKILL.md`，开头的元信息至少有 `name` 和 `description`。只在调用时运行的 skill，为 Claude Code 设 `disable-model-invocation: true`，为 Codex 在 `agents/openai.yaml` 里设 `policy.allow_implicit_invocation: false`。
2. 运行 `./install.sh`，链接到本机。
3. 运行 `claude plugin validate --strict .` 检查。
4. 插件对安装者的行为变了，就提升 `.claude-plugin/plugin.json` 里的 `version`。
5. 同步更新 [README.md](README.md) 和 [README.zh-CN.md](README.zh-CN.md)。

## 许可

[MIT](LICENSE)
