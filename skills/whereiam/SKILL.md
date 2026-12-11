---
name: whereiam
description: 'Brief the user on a session they are coming back to after it sat idle, so they can pick up the thread. Use when the user asks for it (/whereiam, "我在哪", "做到哪了", "刚才在干嘛", "where was I", "catch me up") or returns to a session and plainly no longer knows what it was doing. A one-screen panel drawn like a terminal UI, from the conversation and the current state of its work: what the session is for, where it stopped, what is done and what is open, what changed while it sat, what is waiting on the user, the trail of the session with where it stands, and one next step. Read-only: it checks state and changes nothing.'
argument-hint: "[what you remember, or what you want to know first; optional]"
---

# Where am I

The user works across many sessions in a day. This one sat idle while they were elsewhere, and now they are back without the thread: what this session was for, how far it got, and what it is waiting on. Brief them so they can pick it up within a minute, and change nothing while you do.

What the user added when invoking the skill: $ARGUMENTS

Where that placeholder was left unfilled, read it from the message that invoked the skill. It may be empty. If it is not, it is what the user remembers or what they want to know first: answer that first, and say plainly where their memory and the conversation disagree.

## Rules

- Brief, don't resume. Check state, but change no files, make no commits, start or stop nothing and post nothing. The work goes on only after the user picks the next step.
- Things moved while the session sat. Re-check anything the session left in motion before reporting it; never repeat a state from the conversation as if it were current. When the check and the conversation disagree, report the check and say what changed.
- Stick to facts: call something done only when there is a result to show (a commit, a file, a merged PR, a passing run). Where a check cannot run, say the state is unknown.
- The user is coming back cold. Use the names the session already uses, but say in a few words what each one is the first time it appears.
- Keep it to one screen: the panel below is the whole briefing. If the session sprawled too far for that, give the briefing anyway and offer `/converge` in one line, where it is available.
- Reply in the user's language.

## Steps

### 1. Read the conversation

- Work from the conversation as you have it. Don't read transcript or session files.
- If the conversation was compacted, the part before it survives only as a summary. Use it, and say in the briefing that the early part comes from a summary.
- Find the goal: the user's own words that set it, and any later message that moved it.
- Find where it stopped: the user's last message and your last reply. Look hardest for a question you asked that was never answered, an approval you were waiting for, and a step you said you would take next. That is most often what the user needs to know.
- Note the times where the conversation shows them: when the session started, when it was last active, how long it has sat.
- Split the conversation into its stretches, in order: where a user message turned it to something new, a new stretch starts. Name each in a few words. These make the trail on the panel.

### 2. Check what may have moved

Only what this session touched or started:

- Repository: the current branch and `git status`, and commits since the session's last one. Tell committed, uncommitted and untracked apart, and point out commits or changes this session did not make (another session, or the user, in the meantime).
- Pull requests: merged, closed or open; CI result; new review comments.
- Background work: processes, dev servers, subagents, other sessions and scheduled tasks the session started: still running, finished, or failed.
- Anything else the session left in motion, such as a deployment or a download.

Check and go no further.

### 3. Sort the work

Give every piece of work one status: done, in progress, waiting on the user, open (undecided), or parked. Pieces that were dropped or replaced later in the conversation leave the briefing, or appear once as replaced, so the user does not take both as standing.

## Output

The briefing is a panel drawn in text, like a terminal UI, inside a fenced code block tagged `text` so it keeps its shape. Links and the closing question go below the block, because nothing inside a code block can be clicked.

### The panel

```text
╭─ whereiam ─ sstack · main ─────────────────────────────────
│
│  Add a whereiam skill to sstack
│  ■■■■■■■□□□  3/4 steps     idle 2h 14m     last 14:09
│
├─ Trail ────────────────────────────────────────────────────
│  10:02  found the sstack repo
│  10:05  moved the session into it
│  10:20  wrote whereiam                    ◆ you are here
│
├─ Where it stopped ─────────────────────────────────────────
│  ▸ validated the plugin; README rows added
│  ? "Rename to where-am-i?"                       unanswered
│
├─ Progress ─────────────────────────────────────────────────
│  ✓ skills/whereiam/SKILL.md                     untracked
│  ✓ plugin.json 0.4.0                          uncommitted
│  ◐ dev server on :3000                            running
│  ○ trigger phrases: keep implicit invocation?
│  ‖ a page version, like converge                 parked
│
├─ While you were away ──────────────────────────────────────
│  △ origin/main moved: 2 commits not from this session
│
├─ Waiting on you ───────────────────────────────────────────
│  1  commit the four changed files?
│  2  keep implicit invocation?
│
╰─ Next ▶ commit, then try /whereiam in a fresh session
```

The example shows the shape, not the content: every line of yours comes from steps 1 to 3. How to draw it:

- **Header**: `whereiam`, then the project and branch when there is a repository. Under it, the goal in one line, then a status line: a progress bar, how long the session has sat, and the time it was last active. Leave out what you don't know.
- **Progress bar**: ten cells, `■` done and `□` not, followed by the count it stands for (plan steps, blocks of work, checklist items). Draw it only when the work has a real count; never estimate a percentage.
- **Trail**: the stretches from step 1, oldest first, with their times where known, three to seven lines; merge small ones. Mark the one the session stopped in with `◆ you are here`. Leave the section out when there are fewer than three.
- **Where it stopped**: `▸` for the last thing that happened, one to three lines. `?` for a question or request the last turn left the user, quoted, with `unanswered` on the right.
- **Progress**: one item per line, its status glyph first, its evidence or state on the right: `✓` done, `◐` in progress, `○` open, `‖` parked, `✗` failed. Done items come first.
- **While you were away**: `△` for each difference the checks in step 2 found. Leave the section out when there is none.
- **Waiting on you**: numbered, so the user can answer by number.
- **Next**: the last line closes the box with one next step.

Drawing rules:

- Draw the left border, the section rules and the corners, but no right border: Chinese text and some symbols take two columns, so a right border never lines up.
- Keep lines within about 64 columns, counting each Chinese character as two. Shorten an item rather than wrap it.
- Use only the glyphs above. No emoji: their width differs between terminals.
- Keep section names, items and labels in the user's language; the glyphs stay as they are.
- Leave out any section that would be empty.

### Below the panel

1. Links to the files, PRs and sessions the panel names, on one or two lines.
2. In one sentence, why that next step.
3. When the next step needs the user's go-ahead, end with it as a question on its own line.

If the session has barely started, skip the panel: say so in a line and give only the goal and the next step.

## After the briefing

- When the user corrects the picture, take the correction and go by it.
- When the user picks the next step, or answers what was waiting on them, carry on with the work as usual.
