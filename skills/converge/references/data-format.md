# Converge page data

The page carries its data as JSON in the `<script id="converge-data">` block near the top of `assets/template.html`: replace the `__CONVERGE_DATA__` line in a copy of the template with it. This is the shape of that JSON. The page checks it when it opens and shows any errors in place of the page.

Inside JSON strings, write `<\/` wherever `</` would appear, or the block ends early.

## Text markup

Every text field accepts two marks; everything else is shown as written.

- `「…」` marks the user's own words and renders as a quotation. Copy the words exactly; don't polish them.
- `` `…` `` renders as code: file names, tool names, branches, identifiers.

## Page

| Field | Required | Meaning |
| --- | --- | --- |
| `lang` | no | `zh` (default) or `en`: the language of the page's own headings and legends |
| `title` | yes | Page title, e.g. "会话收敛：<what the session was about>" |
| `subtitle` | no | Session id, date range, how many user messages, time zone; which phases come from a compaction summary |
| `axis` | no | Two or three labels under the phase bar: start, the turning point, now |
| `ui` | no | Overrides for the page's own strings, e.g. `{"docShort": "我写的提案"}` when every `doc` link points at a proposal. Keys: see `UI` in the template |
| `phases` | yes | The conversation in order, below |
| `blocks`, `links` | no | Part two, below. Without blocks the page has part one only |
| `footnote` | no | One line under part two, e.g. which phases left no change |

## Phases (part one)

A phase is a stretch of the conversation about one thing, in chat order. Each opens with the user message that turned the conversation to it.

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | `P1`, `P2`, … in chat order |
| `short` | no | Two to four words for the phase bar; `title` is used when absent |
| `title` | yes | What the phase was about |
| `date` | no | Short date for the phase bar |
| `when` | no | Time range, e.g. "12-04 13:39–14:09", when the conversation shows times |
| `messages` | no | Number of user messages in the phase; sets its width in the bar. Leave it out when unknown, and the phase gets the average width |
| `role` | yes | `main` (the main line), `branch` (went off to the side) or `ended` (finished, nothing left open) |
| `outcome` | yes | `{status, text}`: where the phase ended up |
| `pivot` | no | The message that opened the phase, as `"转入：「…」"`; for the first phase, `"会话从这句开始：「…」"` |
| `topics` | yes | The small topics the phase settled into, in order |

A topic:

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | Phase number plus a letter: `4d` |
| `name` | yes | What was settled or asked, in one line |
| `said` | no | The user's words that started or decided it: `"你说：「…」、「…」"` |
| `result` | yes | `{status, text}`: the outcome in two to six words |
| `to_note` | no | A short note shown before "→ settles into"; the blocks a topic settles into are found from `blocks[].from` |

## Statuses

| `status` | Colour | Use for |
| --- | --- | --- |
| `ok` | green | Done, or the conclusion is in a file |
| `wip` | amber | Written but uncommitted, code not changed yet, or known issues left open |
| `risk` | red | Only in the chat, or open and waiting for the user |
| `neu` | grey | Discussed or answered with nothing to keep; parked; dropped |

## Blocks and links (part two)

A block is one piece of change the topics settle into. A link says one block must be done before another.

Block fields: `id`, `title` (a name the user would use), `note` (one short line), `from` (the topic ids it came from). A block with no links is drawn apart with a dashed border; give it `alone_note` and `alone_provenance` when its independence is itself a claim.

Link fields:

| Field | Required | Meaning |
| --- | --- | --- |
| `from`, `to` | yes | Block ids; `from` must be done first |
| `reason` | yes | Why, in a few words: "让出 artifact 这个名字" |
| `provenance` | yes | Who decided this dependency, below |
| `topic` | no | The topic id it comes from |
| `evidence` | no, but give it | Shown on hover: the user's exact words, or the file and section, or how it was inferred |

Provenance is what lets the user check the page against their own understanding, so be strict:

- `said`: the user said it or chose it in this conversation. Quote them in `evidence`.
- `doc`: it is written in a file, but the user only agreed on the direction or never read it line by line. Name the file and section.
- `guess`: inferred while converging, said by nobody and written nowhere the user has checked. Say how it was inferred. When unsure between `doc` and `guess`, use `guess`.

Layout is automatic: blocks are layered by their dependencies, top to bottom, and long links are routed around the blocks in between. Keep part two to about eight blocks; merge the rest.
