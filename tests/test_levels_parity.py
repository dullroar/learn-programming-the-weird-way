#!/usr/bin/env python3
"""Check that the full level in test-levels.toml matches the PDF release gate workflow.

Known differences between the workflow text and the level:
  1. The workflow sets `artifacts=<dir>` in a shell variable and uses
     `"$artifacts"` in the release commands. The level writes the directory.
  2. The workflow adds ` || status=1` to the release commands so that all
     three builds run. The level runs one command at a time, so it has no suffix.
  3. The workflow has setup lines (apt, pip, npm, browser install). They are not
     checks and are not compared. Only `python`/`python3` lines that run a
     repository script are compared.
  4. The level splits the commands into `commands` (run on this host) and
     `ci_only` (need the render toolchain). Together they must equal the
     workflow commands, in order.
"""
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS_FILE = ROOT / "test-levels.toml"
CHECK_LINE = re.compile(r"^python3? (?:lessons|scripts)/\S+")


def load_level(path=LEVELS_FILE):
    with open(path, "rb") as handle:
        data = tomllib.load(handle)
    level = data["levels"]["full"]
    return level["commands"], level.get("ci_only", []), level.get("ci_workflow")


def workflow_commands(text):
    """Return the repository check commands of a workflow, in order."""
    artifacts = None
    commands = []
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("- run:"):
            line = line[len("- run:"):].strip()
        elif line.startswith("run:"):
            line = line[len("run:"):].strip()
        match = re.fullmatch(r"artifacts=(\S+)", line)
        if match:
            artifacts = match.group(1)
            continue
        if not CHECK_LINE.match(line):
            continue
        line = re.sub(r"\s*\|\| status=1$", "", line)
        if '"$artifacts"' in line:
            if artifacts is None:
                raise ValueError("workflow uses $artifacts before it sets it")
            line = line.replace('"$artifacts"', artifacts)
        commands.append(line)
    return commands


def parity_errors(commands, ci_only, workflow_text):
    expected = workflow_commands(workflow_text)
    actual = list(commands) + list(ci_only)
    errors = []
    for command in expected:
        if command not in actual:
            errors.append(f"missing from level: {command}")
    for command in actual:
        if command not in expected:
            errors.append(f"not in workflow: {command}")
    if not errors and expected != actual:
        errors.append("order differs from workflow")
    overlap = set(commands) & set(ci_only)
    for command in sorted(overlap):
        errors.append(f"in commands and ci_only: {command}")
    return errors


class LevelsParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.commands, cls.ci_only, cls.workflow = load_level()
        assert cls.workflow, "ci_workflow must be set"
        cls.text = (ROOT / cls.workflow).read_text(encoding="utf-8")

    def test_level_matches_workflow(self):
        self.assertEqual(parity_errors(self.commands, self.ci_only, self.text), [])

    def test_workflow_has_commands(self):
        self.assertGreaterEqual(len(workflow_commands(self.text)), 19)

    def test_changed_command_is_found(self):
        changed = list(self.commands)
        changed[1] = changed[1] + " --extra"
        self.assertTrue(parity_errors(changed, self.ci_only, self.text))

    def test_removed_command_is_found(self):
        self.assertTrue(parity_errors(self.commands[1:], self.ci_only, self.text))

    def test_changed_ci_only_command_is_found(self):
        changed = list(self.ci_only)
        changed[-1] = changed[-1].replace("curriculum", "book")
        self.assertTrue(parity_errors(self.commands, changed, self.text))

    def test_added_command_is_found(self):
        self.assertTrue(
            parity_errors(self.commands + ["python lessons/book/test_new.py"], self.ci_only, self.text)
        )

    def test_changed_workflow_text_is_found(self):
        changed = self.text.replace("test_outline.py", "test_other.py")
        self.assertNotEqual(changed, self.text)
        self.assertTrue(parity_errors(self.commands, self.ci_only, changed))


if __name__ == "__main__":
    unittest.main(verbosity=1)
