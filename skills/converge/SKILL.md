---
name: converge
description: 'Pull a sprawling session back together. Use when the conversation keeps branching and focus is gone, whether the user asks for it (/converge, "收敛一下", "converge this") or you notice it yourself; when you start it yourself, ask the user first and go ahead only on their yes. Produces a two-part page: the conversation in chat order, phase by phase, settling into small topics; then the blocks of change those topics settle into, with their dependencies and who decided each one. Recovers the main line, gets conclusions that exist only in the chat into files, and names a single next step.'
argument-hint: "[the main line, or the part to settle first; optional]"
---

# Converge the current session

The user has followed one question into the next until the session has more branches than they can hold: the main line is unclear, and so is what has been decided and what is still open. This skill puts the whole picture on one page, sends the user off with one next step, and loses none of the conclusions already reached.

What the user added when invoking the skill: $ARGUMENTS

Where that placeholder was left unfilled, read it from the message that invoked the skill. It may be empty. If it is not, treat it as the main line the user has in mind or the part they want settled first, and use it to find the main line and order the output. Say so where it contradicts the conversation.

If the user did not ask for this and you are starting it because the session has sprawled, ask first: one line saying the discussion has branched and offering to converge it. Go on only when they agree. If they decline, drop it, and don't offer again until the conversation has branched further.

## Rules

- Converge, don't expand: no new ideas, no further design on any branch. A question that comes up while converging is recorded as parked.
- Change no project files, make no commits and start no sessions until the user confirms. The converge page is the exception.
- Stick to facts: before saying a conclusion is in a file, check that the file says it; before saying something is done, check that there is a result to show.
- Keep the user's understanding and yours apart. Quote the user's own words where they decided something, and mark every dependency you inferred as inferred. The page exists so the user can check your picture against theirs.
- Reply in the user's language and keep the names the session already uses.

## Steps

### 1. Gather the material

- Work from the conversation as you have it: its order, the user's own words and, where they are shown, the times. Don't read transcript or session files.
- If the conversation was compacted, the part before it survives only as a summary. Build those phases from the summary, leave out the times and message counts it does not give, and say in the page's subtitle which phases come from the summary.
- For files the session changed or created, check version control (for example `git status`) and tell committed, uncommitted and untracked apart.
- For other sessions, branches, pull requests or deployments the session mentioned, check where they stand now and go no further.

### 2. Split the conversation into phases

- A phase is a stretch of the conversation about one thing, in chat order. A new phase starts where a user message turned the conversation; quote that message as the phase's pivot.
- Give each phase its outcome and its role: on the main line, a side branch, or finished. Add its time range and its number of user messages where the conversation shows them.
- Settle each phase into small topics, in order: what was asked or decided, the user's words that started or decided it, and the result in a few words. Merge small topics that go the same way; about three to seven per phase.

### 3. Mark the status

Give each topic and each phase one status:

| Status | Page colour | Meaning |
| --- | --- | --- |
| Done | green | Finished, with a result to show: a commit, a deployment, a file |
| Decided, recorded | green, or amber if uncommitted | The conclusion is in a file; name the file |
| Decided, chat only | red | The conclusion is clear but in no file; it is lost when the session ends |
| Open | red | There are candidate answers and the user has to choose |
| Parked | grey | Worth doing, but not now |
| Dropped | grey | Decided against, or replaced by a later conclusion |

"Decided, chat only" and "Open" are what converging is for. When a later conclusion overturned an earlier statement, mark the earlier one dropped and name what replaced it, so the user does not take both as standing.

### 4. Find the main line

- Say what the user set out to achieve and how far the session is from it.
- Mark the phases on the main line (it cannot move until they are settled) and those that went off to the side.
- If the main line itself changed during the discussion, show the turn in the pivots and say "the main line moved from A to B" in the reply, for the user to confirm.

### 5. Settle the topics into blocks of change

- Gather the topics that leave work behind into blocks of change, about eight at most, named as the user would name them. Each block lists the topics it came from.
- Link a block to the blocks that must be done before it, with the reason in a few words.
- Give every link its provenance: `said` when the user said or chose it (quote them), `doc` when it is written in a file the user has not reviewed line by line (name the file), `guess` when you inferred it (say how). When unsure, it is a guess.
- A block with no links is independent; if that is your inference, say so.

### 6. Find each item a home

Give a destination to every item that is "Decided, chat only", "Open" or "Parked", and to every uncommitted change:

- A design conclusion: the design record or proposal it belongs in, following the project's conventions (such as Agent Notes) where it has them.
- An open question: the open questions of the proposal it belongs to, or the user to decide on the spot.
- A parked idea: the project's roadmap or idea-recording skill where it has one; otherwise only the converge report.
- An uncommitted change: a reminder to commit or discard it.

List the destinations only; act on them after the user confirms.

### 7. Name one next step

- Recommend a single next step and say in one sentence why that one.
- List the branches that could move to a session of their own, each with a brief of two or three sentences: what to do, which files, and what done looks like. A session started from a brief needs the brief, not the whole history.

## Output

### The page

The page is one self-contained HTML file: `assets/template.html` with the data in it. Nothing needs installing.

1. Copy `assets/template.html` to `<YYYY-MM-DD>-<what the session was about>.html`. In a project, put it in a directory git ignores (check with `git check-ignore`), such as `artifacts/converge/`; otherwise in the scratchpad or a temporary directory.
2. In the copy, replace the line `__CONVERGE_DATA__` near the top with the data from steps 2 to 5, as JSON in the shape `references/data-format.md` describes. Change nothing else; the template draws the page from the data. Where you cannot copy a file, write the template's whole text with the data in place of that line.
3. Give the user the page: send or open it where the client can, otherwise print its absolute path. The page checks its data when it opens: invalid JSON, unknown topic ids, bad statuses and dependency cycles show in a red box in place of the page, and links without evidence in an amber one. When a browser is at hand, open the page and fix what it reports.

The page has two parts. Part one is the conversation in chat order: a bar of phases sized by messages, then each phase with its pivot and its topics. Part two is the blocks of change with their dependencies, each link labelled with its reason and drawn by its provenance. Layout is automatic.

### The reply

Short, because the page carries the picture:

1. The main line, in a sentence or two, and where it moved if it did.
2. The items to settle: item, status, destination. Only "Decided, chat only", "Open", "Parked" and uncommitted ones.
3. The next step, in one sentence, and the branches that could become sessions.
4. Questions for the user, five at most, each answerable in a word or two. Always ask which inferred links don't match their understanding.

If no file can be written, give the same content as text: the phases in order with their topics, then the blocks and links with provenance.

## After the user confirms

- When the user corrects the picture, change the data in the page and open it again.
- Put each item where the user agreed, then list the files changed.
- If the user wants a branch moved to a new session, start it with the agreed brief when you can; otherwise hand the brief to the user.
- If work continues in this session, go by the converge result and stop citing what it marked dropped.
