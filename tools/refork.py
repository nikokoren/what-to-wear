"""Plan or stage one legacy outfit notice transition, from the repository root."""
import argparse
import hashlib
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

STATE = Path(".github/refork-state.json")
ARCHIVE = Path("legacy/v1/main")
NOTICE = Path("refork.png")
# Pin the reviewed, decoded 768 x 1024 PNG. A different image needs review.
NOTICE_SHA = "3be4632348908211f2458c98024bdb9babd4ae3ca9866e09dffa44fef8475f91"


def checked(path, digest):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Missing or unsafe file: {path}")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected content in {path}. Inspect before retrying.")
    return data


def images(restoring):
    # Restoration must work even if refork.png has since been removed.
    notice = None if restoring else checked(NOTICE, NOTICE_SHA)
    changes = {}
    for line in Path("tools/refork-files.sha256").read_text().splitlines():
        digest, name = line.split()
        if not re.fullmatch(r"[a-z_]+_(dry|rain|snow)\.png", name):
            raise ValueError(f"Invalid legacy filename: {name}")
        original = checked(ARCHIVE / name, digest)
        checked(Path(name), NOTICE_SHA if restoring else digest)
        changes[Path(name)] = original if restoring else notice
    if len(changes) != 58:
        raise ValueError("Expected 58 distinct legacy outfits")
    return changes


def plan(action, now):
    if STATE.is_symlink():
        raise ValueError("Unsafe state file")
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    phase = state.get("phase", "idle")
    due = datetime.fromisoformat(state["due"]) if state else None
    if phase not in ("idle", "waiting", "showing"):
        raise ValueError("Unknown notice phase")
    print(f"Phase: {phase}, next transition: {due or 'none'}")
    if action == "preview":
        changes = images(phase == "showing")
        print("Would restore" if phase == "showing" else "Would replace", len(changes))
        print(*changes, sep="\n")
        return None
    if action == "start":
        if state:
            raise ValueError("Countdown or notice already active")
        images(False)
        return "Schedule legacy notice", {}, "waiting", now + timedelta(days=7)
    if action == "activate":
        if phase == "showing":
            raise ValueError("Notice already active")
        return "Show refork notice on legacy outfits", images(False), "showing", now + timedelta(days=28)
    if action == "cancel":
        if phase != "waiting":
            raise ValueError("No waiting countdown. Use restore for an active notice.")
        return "Cancel legacy notice countdown", {}, None, None
    if action == "restore":
        if phase != "showing":
            raise ValueError("No active notice. Use cancel for a waiting countdown.")
        return "Restore original legacy outfits", images(True), None, None
    if action != "tick":
        raise ValueError("Invalid action")
    if due and now >= due:
        return plan("activate" if phase == "waiting" else "restore", now)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="preview",
                        choices=["preview", "start", "activate", "cancel", "restore", "tick"])
    action = parser.parse_args().action
    if subprocess.check_output(["git", "status", "--porcelain"]):
        raise SystemExit("Use a clean checkout")
    transition = plan(action, datetime.now(timezone.utc))
    if not transition:
        return
    message, changes, phase, due = transition
    for path, data in changes.items():
        path.write_bytes(data)
    if phase:
        STATE.write_text(json.dumps({"phase": phase, "due": due.isoformat()}) + "\n")
        print(f"Next transition due {due.isoformat()}")
    else:
        STATE.unlink()
    subprocess.run(["git", "add", "--", STATE, *changes], check=True)
    subprocess.run(["git", "commit", "-m", message], check=True)


if __name__ == "__main__":
    main()
