"""Self-check for scripts/sync-skills.sh: every skill/command gets linked,
re-running is a no-op, and existing stale links get repointed."""

import os
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "sync-skills.sh"


def _run(home: Path) -> subprocess.CompletedProcess:
    env = {**os.environ, "HOME": str(home)}
    return subprocess.run(
        [str(SCRIPT)], env=env, capture_output=True, text=True, check=True
    )


def test_links_every_skill_and_command(tmp_path):
    _run(tmp_path)

    for skill_dir in (REPO / "skills").iterdir():
        link = tmp_path / ".claude" / "skills" / skill_dir.name
        assert link.is_symlink()
        assert link.resolve() == skill_dir.resolve()

    for command_file in (REPO / "commands").glob("*.md"):
        link = tmp_path / ".claude" / "commands" / command_file.name
        assert link.is_symlink()
        assert link.resolve() == command_file.resolve()


def test_rerun_is_idempotent_and_no_op(tmp_path):
    _run(tmp_path)
    second = _run(tmp_path)
    assert second.stdout == ""


def test_repoints_a_stale_link(tmp_path):
    skills_dst = tmp_path / ".claude" / "skills"
    skills_dst.mkdir(parents=True)
    some_skill = next((REPO / "skills").iterdir())
    stale = skills_dst / some_skill.name
    stale.symlink_to(REPO)  # deliberately wrong target

    _run(tmp_path)

    assert stale.resolve() == some_skill.resolve()
