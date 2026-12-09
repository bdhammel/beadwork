# How to write beads

**Summary.** A bead, an issue in the `bd` tracker, is a message to an agent that cannot ask
you questions, so write it for that reader. A bead holds one theme's verifiable outcome that
a fresh agent can reach in one context, never a single step or a lone finding. Its acceptance
names the deliverable that serves its intention, and holds a further line only when a source
asks for it, because requirements written ahead of the work block shipping once the work's
goals move. A finding found by chance joins the notes of the bead on its theme before it gets
one of its own. Every bead has a
brief that Ben reads and a detail layer that the agent reads. A bead's priority ranks it
against its epic's MVP, and the brief's `## If skipped` lines say what that MVP loses if the
bead is never done and why the bead has its priority. Run labels say how Claude runs the
bead, because an effort size measures human work. A close reason states the result
itself, so that Ben reviews the result without opening a log. A decision recorded on a bead
states its reason beside what was decided, because a decision is often revisited after
everyone has forgotten why it was made. The `bead` skill adds the
workspace, the tracker used for other people's issues, and worked examples from real threads.

## Pick the bead's shape by who reads it

Beads serve three readers, and each needs a different amount of text.

| Reader | Shape | What it must carry |
|---|---|---|
| Your own next session, on a thread you are running | Self-tracking | A session-sized scope, the deliverable in `--acceptance`, and `--parent` / `--deps` for order |
| A subagent you spawn now | Subagent brief | The goal, the scope fence, what is already ruled out, and what to return |
| An agent with no prior context | Cold-start handoff | The full template in "Templates", anchored to a commit, because the code will drift |

All three share four habits, because they decide whether the reader can act alone:

- **The title is a short handle that Ben skims on the board,** at most about 60 characters,
  because the board cuts a longer title at the edge of its row. Start with a specific verb and
  its object, such as "Move CSV export off the event loop", never a vague activity such as
  "look at CSV export". A bead whose result is still unknown, such as most experiments,
  analyses and decisions, takes the question it answers, such as "Does reranker B beat BM25
  on support tickets?", so that the title shows what is being tested without assuming the
  result. A bead that builds, runs or ships something takes a verb, even when its kind is
  experiment. Put the word that tells sibling beads
  apart first, such as the deliverable or the component. Leave baselines, dates, spans,
  sources, approval steps and any second outcome to the summary and acceptance, because a
  title that repeats them is cut off on the board and goes stale when they change.
- **Acceptance names the deliverable, and only what a source asks for,** such as "the PR is
  merged and `make test` exits 0" or "the latency before and after the change is reported on
  the bead". The deliverable shows that the summary's intention is met. Every further line,
  and every number, names its source, as "Requirements need a source" says. Put acceptance in
  `--acceptance`, never only in prose.
- **State what is ruled out,** with the evidence, so that the reader does not repeat a
  dead end.
- **Point at evidence,** such as a file and line, a commit, a log query or a run id, never
  "as discussed".

## Write each bead in two layers: a brief for Ben, then the detail for the agent

Ben reads the brief on the board to learn what the work is for and where it stands, and he
opens the detail only when he wants to. The agent reads both layers, because the brief tells
it what the work is for and so which choices would pass the check but miss the goal. Write
the brief in Ben's terms, and leave every path, flag, commit id and name coined in a session
to the detail. That keeps the brief readable cold and keeps the detail complete.

| Layer | Field | What to write | Writing rule it applies |
|---|---|---|---|
| Brief | Title | A specific verb and its object, or the question that a bead with an unknown result answers, in about 60 characters, as in the first habit | **Name everything explicitly** |
| Brief | `kind:<kind>` and run labels | One kind from the next table, a `ben:` label, and a `mode:` label when the work needs other than the default reasoning effort | Lets Ben list beads by label with `bd list -l`, such as every one-shot he can launch tonight |
| Brief | `## Summary`, first in the description | One to three sentences: the problem in Ben's terms, what the bead changes, and what that unblocks or decides | **Thesis first**; **Give the reason as what the choice buys** |
| Brief | Priority, and `## If skipped` directly after the summary | P0 to P3 from "Priority ranks a bead against its epic's MVP", and four fixed lines that justify it, as in "State what the goal loses if the bead is skipped" | **Give the reason as what the choice buys** |
| Brief | `--acceptance` | The deliverable, in one line, and a further line only for what a source asks for, with the source. For an experiment, the result reported against the question it was run to answer. A decision rule joins acceptance only when Ben or the customer set it, with its date, such as "B ships if recall@10 beats the baseline by 0.05 or more (Ben, 3 Mar)" | **End an analysis on the decision** |
| Brief | `Needs from Ben:` list and the `needs:ben` label | One bullet per question that only Ben can answer, with the options, in the newest dated note or the close reason. Remove the label once he answers, and record his answer as a `Decided` line with its reason, as in "Record each decision with its reason" | **End on action** |
| Brief | Close reason | The result, as in "Close a bead with its result" | **Keep claims checkable** |
| Detail | `## Context`, `## Already known` | Facts with the commit or date they were true at, and what has been ruled out with its evidence | **Point at evidence** |
| Detail | `## Location`, `## Verify first` | Files and functions, the directory and venv each command runs from, and the command that shows the problem still exists | **Commands show where they run** |
| Detail | Dated notes | `bd update <id> --append-notes "<date>: <state and next step>"`, one entry per session. The board shows the newest entry as the current state | **Describe the subject, not the process** |

| Kind | Use it when the bead… |
|---|---|
| `experiment` | trains, runs or scores a model and reports a number |
| `analysis` | answers a question from existing data, runs or code, without a new training run |
| `feature` | adds behaviour to code |
| `bugfix` | corrects wrong behaviour or a wrong number in code |
| `labeling` | produces or audits labels or gold data |
| `doc` | writes or updates a document, a figure or a doc tab |
| `decision` | waits on a person's decision, approval, review or merge |
| `ops` | deploys, moves data, provisions infrastructure or requests access |

For example, a brief reads: "Retraining the reranker on identical inputs changed a third of
its top-1 picks, so no reranker number can be quoted yet. This bead makes the reranker's
decision the same across 5 seeds and reports the spread across seeds. The launch review
needs that before it cites a reranker number." The early-stopping metric, the file and line,
and the run directory belong in the detail.

`bd lint <id>` reports a missing `## Summary`, `## If skipped` or acceptance. The board
also marks a bead with ⚠ when it has no kind or `ben:` label, when its priority disagrees
with its `## If skipped` lines, when its summary holds paths, flags or commit ids, or when an
experiment's result opens without a number. Run `bd lint <id>` before you hand a bead to
anyone.

## Requirements need a source

Requirements written ahead of the work block shipping, because the goals of a fast-moving
project change while the work runs, and a written requirement outlives the goal it served. So
a bead, an epic and every plan drafted for them hold the fewest requirements that deliver the
intention, and each requirement names where it came from. For example, a bead whose intention
is "the export stops stalling other requests" takes "the PR is merged and `make test` exits
0" as its acceptance. A latency bar joins only when Ben or the customer names one, as in "p95
under 2 s (customer ticket 412)".

| Rule | Why |
|---|---|
| A requirement needs a source: Ben's words, the proposal or statement of work, a filed customer item, or a blocking point from a human reviewer. Write the source beside the line | A line without a source is Claude's guess, and a guess in acceptance becomes a finish line that nobody set |
| Claude's own ideas, such as a quality bar, a sub-detail, a threshold, extra hardening, or a finding from its own review, sweep or audit, go in the detail as suggestions | A suggestion can be dropped without asking anyone |
| Quote a bar with its number and its source. Never cite a bar as agreed when nobody set one, and check that the reference itself passes the bar | A bar that the reference fails can never be met |
| When a source reads two ways, write the reading that commits less, and track the other reading as an open question | A narrow reading widens on request, while a wide reading spends work that may not be owed |
| When a filed customer item asks for more than the proposal or statement of work, the proposal wins. Flag the extra ask for pushback, and never build it unasked | The proposal is what was committed, and a tracker item can be written wrong |
| Start broad and tighten on request. A gate, a sign-off or a named owner appears only when a reviewer asks for it | Removing a written requirement needs whoever approved it, and adding one later is cheap |
| A date is a target, not a gate, unless a source calls it a gate | A missed target moves the plan, while a gate stops the work |
| Acceptance changes only when a source changes, with a dated note that names the source. A chance finding never joins acceptance | Done should not grow with every finding |
| When Claude claims a bead, moves it to another epic, or runs `/bead-review`, it drops each acceptance line on the bead that has no source and that the deliverable no longer needs, with a dated note. It raises with Ben a sourced line that looks stale, and any line on an epic | Requirements evolve, and a line that nobody removes keeps blocking. An epic's acceptance sets the MVP and so every P0, which is scope |
| When the written lines and the summary's intention disagree, the intention wins | The lines exist only to serve the intention |

A bead filed before these rules carries no sources, so a missing source on such a bead means
unknown, not invented. Judge each of its lines against the intention when you claim it.

## Priority ranks a bead against its epic's MVP

An epic's MVP is the deliverables that a source commits to, and the epic's `--acceptance`
lists them. The MVP is the only scope that an epic writes down,
because the fuller version of an epic changes while the work runs. Claude judges everything
beyond the MVP bead by bead. Every bead except an epic takes one priority from this table.

| Priority | The bead is | Why |
|---|---|---|
| P0 | Needed by the MVP: a deliverable in the epic's acceptance cannot ship without it | The MVP is the one scope Ben has fixed, so this work cannot be skipped |
| P1 | Needed before Ben would call the epic done, such as a supporting experiment or the UI that makes a feature usable | The MVP passes without it, but the epic is not finished in Ben's terms |
| P2 | An improvement to an epic that is already done | This is the part of the epic that changes most as the work runs |
| P3 | A papercut or minor housekeeping | The epic's completion does not depend on it |

To place a bead below P0, ask "Would Ben call the epic done without this?" No means P1. Yes
means P2, or P3 when the bead is a papercut or housekeeping. These rules keep the priority
current without asking Ben for every move.

| Rule | Why |
|---|---|
| Pass `-p` to every `bd create`, for a bead or an epic | `bd` files an issue without `-p` at P2, which claims a judgment that nobody made |
| A bead's priority is at least as high as the priority of every bead it blocks | The work that needs the blocked bead needs its blocker too, and a script finds a pair that breaks this |
| Claude re-judges a bead's priority when it claims the bead, when it moves the bead to another epic, and in `/bead-review`, and appends a dated note when the priority moves | A priority set at filing goes stale as the epic changes, and a move changes the acceptance that the If skipped lines read against |
| A re-judgment that would move a bead into or out of P0 goes to Ben as a `Needs from Ben:` item, and Claude makes every other move itself | A P0 move changes what the MVP needs, which is scope |
| A bead with no epic is judged against the bead or deliverable it names, and is P3 when it names none | Without an MVP, no work can need it |

An epic takes its priority from a shorter scale, because it ranks a whole thread against
Ben's deliveries rather than against an MVP. Work runs in epic order first and bead order
second, so a P0 bead of a P0 epic comes before a P0 bead of a P1 epic.

| Epic priority | The thread serves | Why |
|---|---|---|
| P0 | A major delivery, such as a customer deliverable or a company-wide program | Ben's critical path runs through these threads |
| P1 | Any other work for the company | It matters, but it is off Ben's critical path |
| P2 | Tooling and housekeeping | It changes how the work runs, not what the company delivers |

An epic is never P3. Its description holds a `## Priority` section directly after its
summary, with one line that names the delivery, such as "P0, because the customer's D1 gate
reads this encoder". Claude proposes the priority when it files the epic, and a P0 epic, or
a move into or out of P0, goes to Ben. When the delivery has a date, set it with
`bd update <epic> --due <date>`.

## State what the goal loses if the bead is skipped

Every bead except an epic justifies its priority with what the epic's MVP loses if the bead
is never done. An agent that finds a defect writes up the defect, and a real defect can
still leave the MVP untouched, because its harm may need a condition that no run meets
today. The `## If skipped` section holds four fixed lines, so that Ben reads every bead on
one scale.

| Line | Question it answers | What to write |
|---|---|---|
| `Goal date:` | Does skipping delay the MVP? | `unchanged`, or `slips:` and the open P0 bead or the epic's acceptance check that waits on this bead |
| `Goal result:` | Does skipping change the MVP's number, or whether it can be quoted? | `unchanged`, or `changes:` and the number or claim that moves |
| `Worst case:` | What is the largest harm? | The harm in plain words. When it needs a condition, add the condition and `true today: yes` or `true today: no` |
| `Priority:` | Why does the bead have its priority? | The priority, then `because` and the reason in one clause |

For example, an epic's acceptance is "users can export a full report while other requests
keep working (customer ticket 412)". The first bead moves the export off the event loop, and
the second retries a dropped upload:

```markdown
## If skipped
- Goal date: unchanged
- Goal result: changes: every other request stalls while an export runs, so the export cannot ship
- Worst case: one export blocks every other request for its full duration
- Priority: P0, because the deliverable cannot ship while the export blocks the event loop

## If skipped
- Goal date: unchanged
- Goal result: unchanged
- Worst case: an upload dropped mid-export is not retried. Only when the bucket is in
  another region; true today: no
- Priority: P2, because the export is done without a retry, which only hardens it
```

The first bead is P0 because its result line stops the epic's deliverable from shipping. The
second is P2, and its worst case is not true today, so it is deferred. These rules stop a
bead from claiming more than its lines show.

| Rule | Why |
|---|---|
| P0 when `Goal date` or `Goal result` changes, and P1 to P3 when both read `unchanged` | The lines read against the epic's acceptance, so the priority cannot claim more of the MVP than they show |
| `slips:` names an open P0 bead that a `blocks` link records, or a deliverable in the epic's acceptance | "This has to happen" must point at what waits, and a bead that only a P1 bead waits on does not delay the MVP |
| `changes:` names the number or claim that moves | A result that only "gets better" moves nothing Ben can check |
| A shift too small to change whether a deliverable ships, or what it can claim, reads `unchanged`, with its size in the worst case, such as "recall reads 1.4% low for every arm alike" | The priority sorts on the deliverable, and the size stays visible |
| When both lines read `unchanged` and the worst case is `true today: no`, file the bead, run `bd defer <id>`, and append the condition that picks it up as a dated note | The work is recorded once, and nobody has to rule it out again |

Write the lines when you file the bead, before the detail, because they decide whether the
bead is worth its detail. When a later finding changes a line, rewrite the line and the
priority together, and append a dated note that says what changed. When the new line would
move the bead into or out of P0, ask Ben first, as the priority rules say.

## A bead is one theme that fits one context

A fresh agent must reach the bead's outcome in one context, starting from the bead alone.
Test the upper bound when you file it: if the bead needs two unrelated deliverables or more
than one PR, it is too big, so split it. A bead is also at least one theme: the outcome Ben
would name in a status update, such as "every reranker run is reproducible and checks its
own validation curve". Related work on one theme is one bead with one deliverable, because
each extra bead makes a fresh session read the same code and thread again.
Split a theme, and planned work, only at these boundaries, because a split anywhere else
creates handoffs that cost more than they save.

| Split here | Why | Example |
|---|---|---|
| Where a fresh session would start with cleared context | The next session reads the bead, not the chat | Port the code and pass the regression in one bead; run the prod job in the next |
| Where the next part needs only a summary of the part before | The upstream close reason becomes the downstream input | "Find the cause" closes with the file and line; "Fix it" starts from that reason |
| Where parts can run in parallel | Each subagent or session takes one bead | Score three folds as three beads, one per subagent |
| Where an approval that a source requires, or a decision only Ben can make, must come before the next step | `bd ready` holds the downstream work back only while the gate is an open bead | "Clear the security review" blocks the prod run |

A `blocks` link means the downstream work cannot start without the upstream output or that
approval. An open question that approves no spend, touches no client deliverable, clears no
security or compliance gate and chooses no scope gets a `kind:decision` bead with no blocks
link. The work proceeds on a stated default that Ben can override, because a question that
blocks holds every bead behind it until he reads it.

The steps inside one bead, such as edit, test, lint and commit, are never beads. Track them
in the session's own task list, or in the bead's notes when they must survive compaction. A
wait on CI, a review or a deploy is a boundary only when the session ends during the wait or
another person must act.

A follow-up that you find by chance, such as a one-line bug spotted mid-task or a blocking
point from a PR review, is always tracked, because untracked it is forgotten. A reviewer's
non-blocking suggestion is a nit: drop it with one note, and track nothing. Track a follow-up
in the first place that fits:

1. **The bead you are working on,** when the finding shares its theme. Record it in that
   bead's notes, and fix it in the same PR when it is cheap. A finding never joins acceptance.
2. **An open, unclaimed bead on its theme,** which `bd search` under the same epic finds.
   Append it there.
3. **A new bead,** one for every finding on that theme, such as all the points from one PR
   review, never one bead per finding.

Two guards stop a fold from costing more than the split it saves:

- **The upper bound wins.** A finding joins a bead only if it lands in that bead's PR and
  leaves its run labels unchanged. A finding that adds a second PR or raises the `ben:` level
  gets its own bead.
- **Never fold toward more Ben.** A finding that a command decides (`ben:none`) never joins a
  `ben:plan` or `ben:pair` bead, because the one-shot would then wait for an approval it does
  not need. When it needs that bead's outcome, add a blocks dependency instead.

A bead's acceptance changes only when a source changes, as "Requirements need a source" says.

## Run labels say how Claude runs a bead

Beads carry run labels instead of an effort size, because writing code costs Claude about
the same at any size. What changes how a bead is run is who decides that it is done, when
Ben must be present, and how much reasoning the work needs. Every bead except an epic or a
`kind:decision` gate carries one `ben:` label. A `mode:` label sets the session's reasoning
effort, and a bead without one runs at `xhigh`, the default. Set the mode when you file the
bead, and re-judge it when you claim the bead, because the work can turn out lighter or harder
than it read.

| Label | Use it when | What the implementer does |
|---|---|---|
| `ben:none` | A command in `--acceptance` decides done, such as a test, a row-for-row diff or a merged PR | Runs it as a background job; Ben skims the PR or close reason |
| `ben:review` | Claude can finish alone, but the result is a reading that Ben must judge before anything builds on it, such as a diagnosis or an experiment's number | Runs unattended and closes with a result headline, which Ben reviews on the board |
| `ben:plan` | The approach approves spend or a GPU-day, touches a client deliverable, clears a security or compliance gate, or chooses scope | Writes the approach as a dated note, adds `needs:ben`, and stops before code or compute |
| `ben:pair` | The context is in Ben's head, such as a client constraint, an unstated preference or a design worked out together | Works only with Ben present. A session started from the board claims the bead, asks its opening questions with a `needs input:` line, and waits for Ben to attach before it changes anything |
| `mode:low` | The work is mechanical and an exact check decides it, such as a rename, a label sweep, a version bump or a one-line fix | Starts the session at `low` reasoning effort |
| No `mode:` label | The work needs ordinary judgment, such as a feature, a bug fix or an analysis | Starts the session at `xhigh` reasoning effort |
| `mode:ultrathink` | The hard part is reasoning in one context, such as a cause nobody has found, a decision rule to design, or results to interpret | Starts the session at `max` reasoning effort, with `ultrathink` in its first message, because the keyword deepens only the turn that holds it |
| `mode:ultracode` | The work splits into three or more independent parts, each a context's worth, such as many files or repos, a sweep or several review lenses | Starts the session with `ultracode` and runs a workflow; parts that share one GPU or one file gain nothing |

A **one-shot** is a bead with `ben:none` and either no `mode:` label or `mode:low`, and the
board marks it one-shot in its labels line. A bead too large for one context is split, or marked `mode:ultracode`
when its parts can run in parallel. A bead whose spec is unclear and that does not need Ben
is written as a `kind:analysis` bead first, whose close reason becomes the spec.

Every way of starting a session applies the bead's reasoning effort. The board's `s` key passes
it to `claude --effort`. A session started by hand runs `claude --effort low` for a `mode:low`
bead, `claude --effort max` for a `mode:ultrathink` bead and `claude --effort xhigh` for any
other bead. A subagent handed a bead gets the Agent tool's `effort` parameter, set to `low` for
a `mode:low` bead, to `max` for a `mode:ultrathink` bead and to `xhigh` for any other bead,
because this rule asks for that level explicitly. A session that is already running when it
claims a bead keeps its own reasoning effort.

A wait on a job, such as CI, a dev build, training or a prod run, takes no label, because the
session waits with Monitor whatever the job's length. Before a wait that can outlive the
session, append the run id or the PR as a dated note, so that a fresh session can read the
result. Never run two GPU jobs at once on a shared GPU. A wait on another person's action
that a source requires is a gate bead with a blocks link, as in "A bead is one theme that
fits one context".

| Bead | Run labels | Why |
|---|---|---|
| Sort same-timestamp rows the same way in either input order | `ben:none` | A unit test decides it, so it is a one-shot |
| Rename the config key `lr` to `learning_rate` | `ben:none mode:low` | A grep and the test suite decide a mechanical rename, so it is a one-shot at low reasoning effort |
| Give missing values their own embedding bucket | `ben:plan` | A new bucket changes the vocabulary and invalidates trained checkpoints, which is Ben's call |
| Why does the reranker's decision change across seeds? | `ben:review mode:ultrathink` | The unstable early stopping needs a diagnosis, then a five-seed retrain, and the spread needs judging |
| Which label scheme should the next model train on? | `ben:pair mode:ultrathink` | The scheme is Ben's choice, and comparing the two schemes' results is the hard part |

When unsure between two `ben:` values, pick the one that involves Ben less, and write the
choice you made as a `Decided (Claude, …)` line, as in "Record each decision with its reason",
because every `ben:plan` and `ben:pair` bead
stops work until Ben reads it, and a wrong reversible default costs less than the wait.

## A thread of work is one epic

Ben runs several threads at once, such as a prod run, a review and a doc, often in parallel
sessions. Each thread is one epic, so that `bd epic status` lists every thread with its
progress, and a session resumes a thread from the epic instead of from chat history.

- **One epic per thread.** A thread is work with an end that spans sessions. Before you
  create an epic, run `bd search "<keywords>"` and continue an existing thread if one matches.
- **Labels go on the epic,** because children inherit them at creation: `repo:<name>` when
  the thread lives in one repo, and `initiative:<slug>` for the initiative it belongs to. An
  initiative is a collection of epics, as in Jira, and the board groups the epics under it. Run
  `bd label list-all` and reuse an existing initiative label before you coin one.
- **The epic's title names the thread in about 45 characters,** such as "CSV export without
  stalls", because the board gives an epic row 18 fewer columns than a bead row. The intention
  goes in the summary, never in the title.
- **The epic states its intention and the deliverables a source commits to.** Its summary
  states the intention in Ben's or the customer's terms. Its `--acceptance` lists only the
  deliverables that Ben, the proposal or a filed customer item commits to, one per line with
  its source, because every child's priority and `## If skipped` lines are measured against
  it. A sub-detail of a deliverable, such as a file format or a test, belongs to the child
  bead that builds it, and only when a source asks for it. Never invent a threshold, and
  write no fuller version, because Claude judges the rest bead by bead. Each open question
  gets a `kind:decision` bead, which the epic lists under `## Open questions`.
- **The epic holds the thread's state.** Its description states the goal, the worktree and
  branch, and links to PRs and docs. At the end of each session, append one dated line, such
  as `bd update <epic> --append-notes "<date>: fold 1 scored; next: open PR"`.
- **Claim children, never the epic.** Every session runs as Ben, so a claim cannot tell
  sessions apart. Before you claim a child, check that it is not already in progress, and
  append the worktree you are working in as a note.
- **Park and finish explicitly.** `bd defer <epic> --until <date>` hides a parked thread and
  its children from `bd ready`. Close a finished epic with a reason that states its result,
  and `bd epic close-eligible` closes epics whose children are all done.
- **Memories point at the epic.** A project memory names the epic id and leaves the status in
  the bead, so that the two never disagree.

A follow-up that belongs to no thread is a standalone bead with an `initiative:` label. When your
own work crosses a split boundary, make it an epic with one child per session-sized piece,
so that `bd ready --parent <epic>` shows the next piece. Write each child's description for
the session that will start it, because by then the context that filed it is gone.

```bash
epic=$(bd create "CSV export without stalls" -t epic -p 1 -l repo:<repo>,initiative:export \
     --acceptance "users can export a full report while other requests keep working (customer ticket 412)" --silent)
a=$(bd create "Move export_csv off the event loop" --parent "$epic" -p 0 \
     -l kind:feature,ben:none --acceptance "make test exits 0 and the PR is merged" --silent)
b=$(bd create "How much latency does the async export save on dev?" --parent "$epic" --deps "$a" -p 1 \
     -l kind:experiment,ben:review --acceptance "the export's latency on dev, before and after the change, is reported on the bead" --silent)
bd update "$a" --claim
bd close "$a" --reason "PR <repo>#123 at 3f2c1ab; asyncio.to_thread offload; 202 + job id"
```

## Close a bead with its result and its follow-ups

Ben reviews results on the board, which reads the close reason as the bead's outcome. For an
experiment, "done" means a result that Ben still has to review, so the close reason states
the result itself. A "PR merged" line or "see the log" does not give him the result. The
close reason has up to four parts:

1. **Headline:** the first line states the number or finding, what it was compared against,
   and, when the bead poses a decision, the decision it supports. The board opens the bead's
   result on this line, so it must stand alone.
2. **Evidence:** a table when there are several arms, folds or classes. Mark any reading of
   the numbers as an interpretation, and name only the limits that change the decision. Then
   link each deliverable: a PR as `repo#N`, a doc URL or tab, or a run directory.
3. **Follow-ups:** a `Follow-ups:` line, then one bullet per suggested next step. Each bullet
   names the bead that carries it, an existing bead on the same theme when there is one.
   Write `Follow-ups: none` when there are none.
4. **Needs from Ben:** a `Needs from Ben:` line, then one bullet per open question with its
   options, when the result leaves a decision that only Ben can make.

```bash
bd close <id> --reason "$(cat <<'EOF'
Reranker B 0.71 vs BM25 0.58 recall@10 on the dev split (+0.13), rule met: B ships.

| Arm | Steps | recall@10 |
|---|---|---|
| BM25 | n/a | 0.58 |
| B | 3k | 0.68 |
| B | 12k | 0.71 |

The gain from 3k to 12k steps suggests B has not converged; a longer run would settle it.
Code <repo>#37; log: the experiment log's reranker tab.

Follow-ups:
- <id> holdout on next month's queries

Needs from Ben:
- Is a 24k-step run worth one GPU-day? Yes: file it under the epic. No: B ships at 12k.
EOF
)"
```

The board flags every follow-up bullet without a bead id as unfiled, so name the bead that
carries any step you would otherwise only mention. File a new one only when no bead on its
theme is open. The board's `n` key lists every open bead and every unreviewed result that holds
a `Needs from Ben:` bullet, each in its own list. A deferred bead parks its question, so `n`
never lists it. The board shows each bullet in the bead's detail. A closed bead counts as
awaiting review until
Ben adds the `reviewed` label with the board's `m` key, or closes the bead himself from its
status menu, so never add that label yourself.

## Record each decision with its reason

A decision recorded on a bead states why it was made, because decisions are revisited weeks
later, and only the reason shows whether a decision still holds. A note such as "Ben chose
12k steps (4 Mar)" records what was decided. A session that later weighs a 24k-step run
cannot tell from that note whether 12k was chosen for its cost, its margin or a deadline, so
it has to ask Ben again, and he may not remember. Write each decision on its own line of a
dated note, led by the word `Decided`, and join its reason to it with `because`. Put nothing
else on that line, because the board skips the whole line when it looks for questions for
Ben:

```bash
bd update <id> --append-notes "<date>: Decided (Ben, chat): reranker B ships at 12k steps over a 24k-step run, because B already beats BM25 by 0.13 recall@10, so a longer run could widen the margin but could not change the decision to ship."
```

The parenthesis names who decided and where, such as chat, a PR review or a Slack thread with
its link. The reason names the evidence or the constraint that the decision rests on, such as
a number, a cost, a client constraint or a date, so that a later reader can check whether the
evidence or the constraint still holds. When Ben chose between options, name the option that
he passed over, as in "B over A, because".

| Rule | Why |
|---|---|
| Record the reason that Ben gave, in his words where he gave them | Ben's reason is the premise that a later session must test |
| When Ben accepted a recommendation, such as by answering "1 yes", record the recommendation's reason and write `accepted the recommendation` in the parenthesis | A recommendation that Ben accepted carries its reason with it |
| Never invent a reason. When Ben gave no reason and accepted no recommendation, write `reason not stated` and the options that he chose between | A guessed reason that reads as Ben's sends a later session to test the wrong premise |
| When the reason is not stated, ask Ben for it in one line of the chat reply that reports the decision, and keep working while he answers. A guess at the reason may follow `reason not stated`, marked as Claude's reading | Ben can give the reason in a few words while the decision is fresh, and a guess marked as Claude's reading cannot pass for his reason |
| Put the `Decided` line on the bead that the decision governs, and on the epic as well when the decision changes the epic's scope or acceptance | A session that revisits a decision starts from the bead that the decision governs |
| A `kind:decision` bead closes with its `Decided` line as its close reason | The board opens a closed bead on its close reason, so Ben reads the decision and its reason first |
| The `Decided` line records every decision on a bead: Ben's answer to a `Needs from Ben:` item, a change to acceptance, a move into or out of P0, and a default that Claude or `/bead-review` takes for Ben, with `Claude` or `bead-review` as the decider | One lead word makes the records findable: `bd list --all --notes-contains "Decided"` finds the decisions in notes, and `bd list --all -l kind:decision` finds the decision beads, whose `Decided` line is the close reason. The board never counts a `Decided` line as a question for Ben, whatever its reason says |
| An acceptance line keeps its short source, such as "(Ben, 3 Mar)", and the `Decided` line of the same date holds the reason | Acceptance stays a short list of what done means, so the reason sits in the note beside it |
| When text elsewhere restates a decision, as a later bead's description can, the text carries the reason in a `because` clause or names the bead that holds the `Decided` line | A decision restated without its reason loses the reason one bead later |
| Before Claude reopens or reverses a recorded decision, it quotes the `Decided` line and says which part of the reason no longer holds. A decision recorded before this rule often has no `Decided` line and no reason, so Claude quotes the old record and treats its reason as not stated, never as absent | The reason is what a revisit tests, and an old record without a reason means the reason is unknown, not that there was none |
| A reversal is a new `Decided` line that names the decision that it replaces, with the reversal's own reason | A reversal recorded without its own reason leaves the next revisit with no reason to test |

## Templates

### Subagent brief

When a subagent's task is a bead's deliverable, file the bead first if none exists, and make
its description the brief. A subagent that only reads or looks something up gets a
self-contained brief in its prompt instead, and no bead. Claim the bead yourself before you
spawn, because claims are per actor and every agent runs as Ben. Then pass the subagent the
id with these instructions:

> Your task is bead `<id>`. Run `bd show <id>` and follow it. Append progress with
> `bd update <id> --append-notes "..."`. When done, run `bd close <id> --reason "<finding>"`,
> where the finding states the result with its links and ends with a `Follow-ups:` list,
> and return the same finding. If you are blocked, append the blocker as a note and return
> without closing.

```markdown
## Summary
<The goal in one to three sentences, written for Ben as well as the subagent.>

## If skipped
<The four lines from "State what the goal loses if the bead is skipped".>

## Scope
In: <files, modules, question>. Out: <what not to touch or chase>.

## Already known
<What you have ruled out, with evidence, and the facts the subagent should trust.>

## Return
<The exact shape you want back, such as "the file and line of the cause, and one sentence
on why", or "a table of endpoint, latency before, latency after".>
```

Parallel subagents can each write their own bead, because concurrent `bd create` calls all
succeed. Read results back with `bd show <id>` after the subagents return.

### Cold-start handoff

Deferred work gets the full description, a `repo` label and the run labels. Write the
description to `${CLAUDE_JOB_DIR:-$TMPDIR}/bead-<slug>.md`, then file it:

```bash
bd create "<short title: verb and object, or the question>" -t task|bug|chore -p <0-3> \
  -l repo:<repo>,kind:<kind>,ben:<none|review|plan|pair>[,mode:<low|ultrathink|ultracode>] \
  --acceptance "<the deliverable, plus any line a source asks for, with its source>" \
  --body-file "${CLAUDE_JOB_DIR:-$TMPDIR}/bead-<slug>.md" --silent
```

`repo` is the main repo's name, never a worktree's. Set the priority by "Priority ranks a
bead against its epic's MVP". Add `--deps discovered-from:<id>` when the follow-up came out
of another bead. Report one line, such as "Tracked **<id>** — <title>", then return to the core work.

The reader has no memory of this session, so anchor every claim to something it can check.

```markdown
## Summary
<One to three plain sentences: what changes and why it matters.>

## If skipped
- Goal date: <unchanged, or slips: the P0 bead or epic acceptance check that waits>
- Goal result: <unchanged, or changes: the number or claim that moves>
- Worst case: <the largest harm, with its condition and "true today: yes" or "no">
- Priority: <P0 to P3>, because <the reason in one clause>

## Context
<Where this came up and why it matters. State the commit or date the facts were true at,
such as "as of <repo> 3f2c1ab".>

## Objective
<One sentence: what "done" looks like.>

## How it runs
**`ben:<value>`** because <who or what decides done>. <`mode:` with one reason, or
"Runs at xhigh, the default.">. <"One-shot." when the bead is one.>

## Location
- `path/to/file.py` — `function_or_class`

## Already known
<Facts established and approaches ruled out, each with its evidence.>

## Suggested Approach
1. <step>

## Verify first
<The command that shows the problem still exists, because the code may have moved on.>
```

These rules live in a public repo, so every example in this file is generic. Examples
drawn from real work, the workspace location and the tracker for issues that other teams own
stay in the `bead` skill.
