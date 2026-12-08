---
name: converge
description: Pull a sprawling session back together when the conversation keeps branching and focus is gone. Maps the topic tree, marks where each branch stands, recovers the main line, gets conclusions that exist only in the chat into files, and names a single next step. Runs only when the user invokes it: /converge in Claude Code, or picked with $ in Codex.
argument-hint: "[the main line, or the part to settle first; optional]"
disable-model-invocation: true
---

# Converge the current session

The user has followed one question into the next until the session has more branches than they can hold: the main line is unclear, and so is what has been decided and what is still open. This skill puts the whole picture on one screen, sends the user off with one next step, and loses none of the conclusions already reached.

What the user added when invoking the skill: $ARGUMENTS

Where that placeholder was left unfilled, read it from the message that invoked the skill. It may be empty. If it is not, treat it as the main line the user has in mind or the part they want settled first, and use it to find the main line and order the output. Say so where it contradicts the conversation.

## Rules

- Converge, don't expand: no new ideas, no further design on any branch. A question that comes up while converging is recorded as parked.
- Change no files, make no commits and start no sessions until the user confirms.
- Stick to facts: before saying a conclusion is in a file, check that the file says it; before saying something is done, check that there is a result to show.
- Reply in the user's language and keep the names the session already uses.

## Steps

### 1. Gather the material

- If the conversation was compacted, its earlier part survives only as a summary. When the summary gives the path of the full transcript (usually `~/.claude/projects/<project>/<session id>.jsonl`), use the user's messages there to recover where each branch started and turned; don't read the whole file.
- For files the session changed or created, check version control (for example `git status`) and tell committed, uncommitted and untracked apart.
- For other sessions, branches, pull requests or deployments the session mentioned, check where they stand now and go no further.

### 2. Draw the topic tree

- The root is the problem the user set out to solve. Each branch hangs, in the order it came up, under the topic that led to it.
- One line per node: the topic and its status. Draw it in a code block.
- Past 12 nodes, merge small branches that go the same way into one node.

### 3. Mark the status

Give each branch one status:

| Status | Meaning |
| --- | --- |
| Done | Finished, with a result to show: a commit, a deployment, a file |
| Decided, recorded | The conclusion is in a file; name the file, and say if it is uncommitted |
| Decided, chat only | The conclusion is clear but in no file; it is lost when the session ends |
| Open | There are candidate answers and the user has to choose |
| Parked | Worth doing, but not now |
| Dropped | Decided against, or replaced by a later conclusion |

"Decided, chat only" and "Open" are what converging is for. When a later conclusion overturned an earlier statement, mark the earlier one dropped and name what replaced it, so the user does not take both as standing.

### 4. Find the main line

- Say what the user set out to achieve and how far the session is from it.
- Say which branches are on the main line (it cannot move until they are settled) and which went off to the side.
- If the main line itself changed during the discussion, say "the main line moved from A to B" and let the user confirm it.

### 5. Find each item a home

Give a destination to every branch that is "Decided, chat only", "Open" or "Parked", and to every uncommitted change:

- A design conclusion: the design record or proposal it belongs in, following the project's conventions (such as Agent Notes) where it has them.
- An open question: the open questions of the proposal it belongs to, or the user to decide on the spot.
- A parked idea: the project's roadmap or idea-recording skill where it has one; otherwise only the converge report.
- An uncommitted change: a reminder to commit or discard it.

List the destinations only; act on them after the user confirms.

### 6. Name one next step

- Recommend a single next step and say in one sentence why that one.
- List the branches that could move to a session of their own, each with a brief of two or three sentences: what to do, which files, and what done looks like. A session started from a brief needs the brief, not the whole history.

## Output

One screen at most, in this order:

1. The topic tree.
2. The items to settle: branch, status, destination. Only "Decided, chat only", "Open", "Parked" and uncommitted ones.
3. The main line, in a sentence or two.
4. The next step, in one sentence, and the branches that could become sessions.
5. Questions for the user, five at most, each answerable in a word or two.

Don't retell finished branches or write long explanations.

## After the user confirms

- Put each item where the user agreed, then list the files changed.
- If the user wants a branch moved to a new session, start it with the agreed brief when you can; otherwise hand the brief to the user.
- If work continues in this session, go by the converge result and stop citing what it marked dropped.
