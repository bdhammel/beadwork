#!/usr/bin/env python3
"""Check the overseer's registry, hook and shell guard on synthetic sessions and beads.

  ./test_overseer.py        exits 1 on any failed check

Every check uses an in-memory registry and synthetic payloads, so it reads no real session, bead or setting.
"""
import copy
import importlib.machinery
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_loader = importlib.machinery.SourceFileLoader("overseer", os.path.join(HERE, "overseer"))
ov = importlib.util.module_from_spec(importlib.util.spec_from_loader("overseer", _loader))
_loader.exec_module(ov)

failures: list[str] = []
NOW = 1_800_000_000.0
A, B, C = "aaaaaaaa-0000-4000-8000-000000000001", "bbbbbbbb-0000-4000-8000-000000000002", "cccccccc-0000-4000-8000-000000000003"


def check(ok: bool, what: str) -> None:
    print(("PASS " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


def session(sid: str, name: str = "", state: str = "working", kind: str = "background") -> dict:
    """A listed session. One whose turn has ended is idle, and any other is running a turn."""
    return {"sessionId": sid, "id": sid[:8], "name": name, "cwd": "/work", "kind": kind, "state": state,
            "status": "busy" if state in ov.LIVE_STATES else "idle", "startedAt": int(NOW * 1000)}


def bead(bid: str, status: str = "in_progress", **kw) -> dict:
    return {"id": bid, "title": f"Title of {bid}", "status": status, "issue_type": "task", "labels": ["ben:none"],
            "description": "", "dependencies": [], **kw}


def bash(sid: str, command: str) -> dict:
    return {"hook_event_name": "PostToolUse", "session_id": sid, "cwd": "/work", "tool_name": "Bash",
            "tool_input": {"command": command}, "tool_response": {"stdout": ""}}


def keys(db, handled: bool | None = None) -> set:
    rows = db.execute("SELECT key, handled_at FROM events").fetchall()
    return {r["key"] for r in rows if handled is None or (r["handled_at"] is not None) == handled}


def check_claims() -> None:
    """Two sessions claim one bead: the hook tells the second at once, and refresh reports and then clears the event."""
    db = ov.connect(":memory:")
    both = [session(A, "first"), session(B, "second")]
    listed = lambda: both  # noqa: E731
    parsed = ov.bd_calls('cd /x && bd update ent-aaa.4 --claim 2>&1 | tail -2; bd close ent-aaa.3 --reason "see ent-zzz.9"\n'
                         "bd update ent-aaa.5 --append-notes 'x'; bd update --help --claim")
    check(parsed == [("claim", ["ent-aaa.4"]), ("release", ["ent-aaa.3"])],
          "the hook reads a claim and a release from a shell command, and ignores a note, a help call and ids in a reason")
    first = ov.record_hook(db, bash(A, "bd update ent-aaa.4 --claim"), NOW, listed)
    again = ov.record_hook(db, bash(A, "bd update ent-aaa.4 --claim"), NOW + 1, listed)
    second = ov.record_hook(db, bash(B, "bd update ent-aaa.4 --claim"), NOW + 2, listed)
    check(first == "" and again == "" and "ent-aaa.4" in second and 'aaaaaaaa "first"' in second,
          "a second session that claims a held bead is told which live session holds it, and a repeat claim is silent")
    beads = {"ent-aaa.4": bead("ent-aaa.4")}
    ov.refresh(db, both, beads, {}, NOW + 3)
    detail = db.execute("SELECT detail FROM events WHERE key = 'dup:ent-aaa.4'").fetchone()
    check(detail is not None and detail["detail"].index("aaaaaaaa") < detail["detail"].index("bbbbbbbb"),
          "refresh reports one bead held by two live sessions, earliest claim first")
    parked = [session(A, "first", state="done"), session(B, "second")]
    ov.refresh(db, parked, beads, {}, NOW + 4)
    takeover = ov.record_hook(db, bash(C, "bd update ent-aaa.4 --claim"), NOW + 4, lambda: [*parked, session(C, "third")])
    check("dup:ent-aaa.4" not in keys(db) and 'bbbbbbbb "second"' in takeover and "aaaaaaaa" not in takeover,
          "a parked holder makes no event, and a new claim is warned about the live holder alone")
    ov.record_hook(db, bash(B, "bd unclaim ent-aaa.4"), NOW + 4, lambda: parked)
    ov.record_hook(db, bash(C, "bd unclaim ent-aaa.4"), NOW + 4, lambda: parked)
    soft = ov.record_hook(db, bash(C, "bd update ent-aaa.4 --claim"), NOW + 4, lambda: [*parked, session(C, "third")])
    busy = {**session(A, "first", state="done"), "status": "busy"}
    check("can still resume" in soft and 'aaaaaaaa "first"' in soft and ov.is_live({**busy, "listed": 1}),
          "a claim on a bead that only a parked session holds is told so, and a session running a turn is live in any state")
    ov.record_hook(db, bash(C, "bd unclaim ent-aaa.4"), NOW + 4, lambda: parked)
    ov.record_hook(db, bash(B, "bd update ent-aaa.4 --claim"), NOW + 4, lambda: both)
    ov.refresh(db, both, beads, {}, NOW + 5)
    ov.record_hook(db, bash(B, "bd unclaim ent-aaa.4"), NOW + 6, listed)
    ov.refresh(db, both, beads, {}, NOW + 7)
    check("dup:ent-aaa.4" not in keys(db), "the overlap clears when one session releases the bead")


def check_refresh() -> None:
    """Refresh derives claims from session names, phases from pull requests, and the orphan and done events."""
    db = ov.connect(":memory:")
    beads = {"ent-aaa.1": bead("ent-aaa.1"), "ent-aaa.18": bead("ent-aaa.18"), "ent-aaa.2": bead("ent-aaa.2")}
    sessions = [session(A, "ent-aaa.1 Title of the bead"), session(B, "fix-tests"), session(C, "ent-aaa.2 Other")]
    db.execute("INSERT INTO dispatched VALUES (?,?,?)", (C[:8], "ent-aaa.2", NOW))
    ov.refresh(db, sessions, beads, {}, NOW)
    held = {(r["session_id"], r["bead_id"]) for r in db.execute("SELECT * FROM claims")}
    ov.record_hook(db, bash(B, "bd update fix-tests --claim"), NOW)
    ov.refresh(db, sessions, beads, {}, NOW)
    check(held == {(A, "ent-aaa.1"), (C, "ent-aaa.2")}
          and not db.execute("SELECT 1 FROM claims WHERE bead_id = 'fix-tests'").fetchone(),
          "a session named after a known bead holds it, and a name or a claim that only looks like a bead id holds nothing")
    prs = {"me/ent-aaa.18-slug": {"url": "https://github.com/o/repo/pull/7", "isDraft": True, "state": "OPEN"}}
    check(ov.phase_of("ent-aaa.18", beads["ent-aaa.18"], prs) == "pr-draft repo#7"
          and ov.phase_of("ent-aaa.1", beads["ent-aaa.1"], prs) == "claimed"
          and ov.phase_of("ent-aaa.1", bead("ent-aaa.1", "closed"), prs) == "closed",
          "a bead's phase comes from the pull request on its own branch, and ent-aaa.1 does not match ent-aaa.18's branch")
    ov.refresh(db, [session(B, "fix-tests"), session(C, "ent-aaa.2 Other", state="done")], beads, {}, NOW + 1)
    check({"orphan:ent-aaa.1:aaaaaaaa", "orphan:ent-aaa.2:cccccccc"} <= keys(db),
          "an in-progress bead reports when its session is gone, or when its dispatched worker ended its turn")
    db.execute("UPDATE events SET handled_at = ? WHERE key LIKE 'orphan:%'", (NOW + 2,))
    closed = {**beads, "ent-aaa.2": bead("ent-aaa.2", "closed")}
    ov.refresh(db, [session(B, "fix-tests"), session(C, "ent-aaa.2 Other", state="done")], closed, {}, NOW + 3)
    check("done:ent-aaa.2" in keys(db, handled=False) and "orphan:ent-aaa.2:cccccccc" not in keys(db)
          and "orphan:ent-aaa.1:aaaaaaaa" in keys(db, handled=True),
          "a closed worker bead reports once as done, its orphan event clears, and a handled event stays handled")
    text = ov.render(db, closed, NOW + 3)
    ov.DB_PATH, real_connect, ov.connect = ":memory:", ov.connect, lambda path=None: db
    ov.main(["ack", "done:ent-aaa.2"])
    ov.connect = real_connect
    ov.refresh(db, [session(B, "fix-tests"), session(C, "ent-aaa.2 Other", state="done")], closed, {}, NOW + 4)
    check("HANDLED, STILL TRUE" in text and "NEEDS HANDLING" in text and "cccccccc  done     worker" in text
          and "done:ent-aaa.2" not in keys(db),
          "the status lists each session with its role, separates handled events from new ones, and drops a done event once handled")


def check_asks_and_targets() -> None:
    """A final message's ask is recorded and reported only while the session is not working, and shared targets overlap."""
    db = ov.connect(":memory:")
    message = ("The sweep is running.\n\nresult: three charts are published.\n\n---\n\n## 👉👉 Actions for you\n\n"
               "1. **Run `! login` before 17:30 UTC.**\n   - Why: the login needs your browser.")
    stop = {"hook_event_name": "Stop", "session_id": A, "last_assistant_message": message}
    ov.record_hook(db, stop, NOW)
    check(ov.ask_in(message).startswith("## 👉👉 Actions for you") and ov.ask_in("needs input: which repo?") != ""
          and ov.ask_in("result: done. No actions are needed.") == "",
          "an ask is the text from an actions or decisions heading, or a needs input line, and plain prose is no ask")
    ov.refresh(db, [session(A, "charts", state="working")], {}, {}, NOW + 1)
    working = keys(db)
    ov.refresh(db, [{**session(A, "charts", state="blocked"), "status": "busy"}], {}, {}, NOW + 2)
    waiting = keys(db)
    ov.record_hook(db, {**stop, "last_assistant_message": "result: the login worked."}, NOW + 3)
    ov.refresh(db, [session(A, "charts", state="done")], {}, {}, NOW + 4)
    check(working == set() and len(waiting) == 1 and next(iter(waiting)).startswith("ask:aaaaaaaa:") and keys(db) == set(),
          "a session's ask reports once its turn has ended, even while a background job keeps it busy, and clears when its next final message asks nothing")

    both = [session(A, "charts"), session(B, "tables")]
    publish = {"hook_event_name": "PostToolUse", "cwd": "/work", "tool_name": "mcp__claude-artifacts__publish_files",
               "tool_input": {"slug": "deck-1", "files": []}, "tool_response": "{}"}
    created = {**publish, "tool_input": {"files": []}, "tool_response": [{"type": "text", "text": '{"slug": "deck-9"}'}]}
    doc = {**publish, "tool_name": "mcp__claude_ai_Claude_Docs__update", "tool_input": {"container": {"kind": "project", "id": "doc-1"}}}
    first = ov.record_hook(db, {**publish, "session_id": A}, NOW + 5, lambda: both)
    second = ov.record_hook(db, {**publish, "session_id": B}, NOW + 6, lambda: both)
    check(first == "" and "artifact:deck-1" in second and "aaaaaaaa" in second
          and ov.resource_of(created["tool_name"], created["tool_input"], created["tool_response"]) == "artifact:deck-9"
          and ov.resource_of(doc["tool_name"], doc["tool_input"], "") == "doc:doc-1"
          and ov.resource_of("Read", {"slug": "x"}, "") is None,
          "a second session that publishes to one artifact is told who else writes it, and each write tool names its target")
    ov.refresh(db, both, {}, {}, NOW + 7)
    fresh = "res:artifact:deck-1" in keys(db)
    ov.refresh(db, both, {}, {}, NOW + 7 + ov.RESOURCE_WINDOW_S)
    check(fresh and "res:artifact:deck-1" not in keys(db),
          "two live sessions on one artifact report as an overlap, until the earlier write is a day old")


def check_guard() -> None:
    """The overseer agent's shell guard allows its reads and its own commands, and refuses everything that changes work."""
    allowed = ["overseer status", "bd show ent-aaa.1 --json | head -40", "bd ready --parent ent-aaa && overseer watch",
               'bd note ent-aaa "2026-01-05: ent-aaa.1 closed; next: ent-aaa.2"', "claude agents --json 2>/dev/null",
               "claude logs 1a2b3c4d", "gh pr view 12 --repo o/r", "git -C /repo log --oneline -5",
               'overseer decide "dup:ent-aaa.1" "the session with the open pull request continues"',
               "overseer dispatch ent-aaa.1"]
    refused = ["rm -rf /tmp/x", "bd close ent-aaa.1 --reason done", "bd update ent-aaa.1 --claim", "bd update ent-aaa.1 --status=closed",
               "bd -C /x unclaim ent-aaa.1", "claude stop 1a2b3c4d", 'claude --bg "do the work"', "overseer install-hook",
               "bd list\npython3 edit.py", "bd list > out.txt", "echo $(cat secrets)", "git commit -am x", "gh pr merge 12",
               "bd show ent-aaa.1; sed -i s/a/b/ file.py", "cat <<'EOF' > f\nx\nEOF"]
    wrong = [c for c in allowed if ov.guard_refusal(c)] + [c for c in refused if not ov.guard_refusal(c)]
    check(not wrong, f"the guard allows the overseer's reads and refuses every command that changes work{': ' + repr(wrong) if wrong else ''}")


def check_dispatch_and_settings() -> None:
    """Dispatch refuses a held bead and a full worker cap, and the hook install is idempotent and reversible."""
    db = ov.connect(":memory:")
    beads = {f"ent-aaa.{n}": bead(f"ent-aaa.{n}", "open") for n in range(1, 8)}
    beads["ent-aaa"] = bead("ent-aaa", "open", issue_type="epic")
    workers = [session(f"{n}{n}{n}{n}{n}{n}{n}{n}-0000-4000-8000-00000000000{n}", f"ent-aaa.{n} Title") for n in range(1, 5)]
    ov.refresh(db, workers[:1], beads, {}, NOW)
    held, epic, free = (ov.dispatch_refusal(db, b, beads) for b in ("ent-aaa.1", "ent-aaa", "ent-aaa.5"))
    for w in workers:
        db.execute("INSERT INTO dispatched VALUES (?,?,?)", (w["id"], w["name"].split()[0], NOW))
    ov.refresh(db, workers, beads, {}, NOW + 1)
    full = ov.dispatch_refusal(db, "ent-aaa.5", beads)
    ov.refresh(db, workers[:3] + [session(workers[3]["sessionId"], workers[3]["name"], state="done")], beads, {}, NOW + 2)
    check("already held" in held and "epic" in epic and free == "" and "cap" in full
          and ov.dispatch_refusal(db, "ent-aaa.5", beads) == "" and ov.dispatch_refusal(db, "ent-zzz.1", beads) != "",
          f"dispatch refuses a held bead, an epic, an unknown bead and a {ov.MAX_WORKERS}-worker cap, and allows a free bead under the cap")

    before = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "other"}]}]}, "env": {"X": "1"}}
    settings = copy.deepcopy(before)
    added, repeat = ov.edit_settings(settings, True), ov.edit_settings(settings, True)
    events = {event: [h["command"] for e in entries for h in e["hooks"]] for event, entries in settings["hooks"].items()}
    removed = ov.edit_settings(settings, False)
    check(added and not repeat and events == {"Stop": ["other", ov.HOOK_COMMAND], "PostToolUse": [ov.HOOK_COMMAND]}
          and removed and settings == before,
          "installing the hooks twice adds them once beside existing hooks, and uninstalling restores the settings exactly")


def main() -> int:
    check_claims()
    check_refresh()
    check_asks_and_targets()
    check_guard()
    check_dispatch_and_settings()
    print(f"\n{len(failures)} failed" if failures else "\nall checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
