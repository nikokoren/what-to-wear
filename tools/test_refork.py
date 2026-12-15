"""Exercise the notice lifecycle in a private temporary Git repository."""
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import refork

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as folder:
    repo = Path(folder)

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()

    def run(action, success=True):
        result = subprocess.run([sys.executable, "tools/refork.py", action], cwd=repo,
                                text=True, capture_output=True)
        assert (result.returncode == 0) == success, result.stdout + result.stderr
        assert not git("status", "--porcelain")
        return result.stdout

    def expire():
        state = repo / refork.STATE
        data = json.loads(state.read_text())
        data["due"] = "2000-01-01T00:00:00+00:00"
        state.write_text(json.dumps(data))
        git("commit", "-qam", "Simulate elapsed time")

    git("init", "-q")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.org")
    (repo / ".github").mkdir()
    names = {line.split()[1] for line in (root / "tools/refork-files.sha256").read_text().splitlines()}
    for path in [*map(Path, names), *(refork.ARCHIVE / n for n in names),
                 refork.NOTICE, Path("404.png"), Path("sprites/coat_dry.png"),
                 Path("tools/refork-files.sha256"), Path("tools/refork.py")]:
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / path, repo / path)
    git("add", ".")
    git("commit", "-qm", "Originals")
    baseline = git("rev-parse", "HEAD")
    assert set(run("preview").splitlines()[2:]) == names
    run("tick")
    assert git("rev-parse", "HEAD") == baseline
    for action, days in [("start", 7), ("tick", 28)]:
        start = datetime.now(timezone.utc)
        run(action)
        due = datetime.fromisoformat(json.loads((repo / refork.STATE).read_text())["due"])
        assert start <= due - timedelta(days=days) <= datetime.now(timezone.utc)
        current = git("rev-parse", "HEAD")
        run("tick")
        run("start", False)
        assert current == git("rev-parse", "HEAD")
        expire()
    assert set(git("diff", "--name-only", baseline).splitlines()) == names | {str(refork.STATE)}
    assert "Would restore 58" in run("preview")
    run("tick")
    assert not git("diff", baseline)
    run("start")
    run("cancel")
    run("tick")
    assert not git("diff", baseline)
    run("activate")
    run("restore")
    assert not git("diff", baseline)
    for name in ("warm_dry.png", "refork.png"):
        (repo / name).write_bytes(b"unexpected change")
        git("commit", "-qam", "Simulate changed file")
        run("activate", False)
        git("restore", "--source", baseline, "--", name)
        git("commit", "-qam", "Restore test fixture")
    assert not git("diff", baseline)
    print("Passed scheduled and manual transitions, cancellation, integrity checks and exact restoration")
