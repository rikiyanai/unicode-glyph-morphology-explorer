"""The browser version runs the unmodified viewer on its own curses module."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# A separate process, because the page's curses module replaces the real one.
PROGRAM = """
import asyncio, sys, types
root = sys.argv[1]
sys.path[:0] = [root + "/web/py", root + "/scripts"]
keys = [ord("j"), ord("/"), *map(ord, "25a0"), 10, ord("q")]
host = types.ModuleType("glyph_host")
async def next_key(delay):
    return keys.pop(0)
host.nextKey, host.draw = next_key, lambda text: None
sys.modules["glyph_host"] = host
import curses, web_main
viewer = web_main.load_viewer("glyph_morphology_browser")
sys.stdout, out = web_main.Terminal(), sys.stdout
sys.argv = ["browser", "--block", "CJK Strokes"]
viewer.main()
run, rest = curses.take_program()
screen = curses.Window(36, 130)
asyncio.run(run(screen, *rest))
out.write("\\n".join("".join(row) for row in screen._text))
"""


class WebViewer(unittest.TestCase):
    def test_find_moves_to_the_requested_glyph(self) -> None:
        result = subprocess.run([sys.executable, "-c", PROGRAM, str(ROOT)],
                                check=True, text=True, capture_output=True)
        self.assertIn("Geometric Shapes", result.stdout)
        self.assertIn("U+25A0  BLACK SQUARE", result.stdout)

    def test_workflow_deploys_only_by_hand(self) -> None:
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text()
        triggers = workflow.split("on:\n", 1)[1].split("\n\n", 1)[0]
        self.assertEqual(triggers.strip(), "workflow_dispatch:")


if __name__ == "__main__":
    unittest.main()
