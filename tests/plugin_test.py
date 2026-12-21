"""Check both marketplace paths and run the hook from a path with spaces."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import shutil

ROOT = Path(__file__).resolve().parents[1]


class Plugin(unittest.TestCase):
    def test_default_and_opt_out(self):
        with tempfile.TemporaryDirectory(prefix="local plugins ") as temp:
            market = Path(temp) / "standalone"
            for item in (".agents", ".claude-plugin", "plugins"):
                shutil.copytree(ROOT / item, market / item)
            manifests = list(market.rglob("marketplace.json"))
            self.assertEqual(len(manifests), 2)
            for manifest in manifests:
                catalog = json.loads(manifest.read_text())
                self.assertEqual(catalog["name"], "plain-proof")
                source = catalog["plugins"][0]["source"]
                rel = source["path"] if isinstance(source, dict) else source
                self.assertEqual(market / rel, market / "plugins/im-stupid")
                self.assertTrue((market / rel / "skills/im-stupid/SKILL.md").is_file())
            plugin = market / "plugins/im-stupid"
            config = json.loads((plugin / "hooks/hooks.json").read_text())["hooks"]
            self.assertEqual(list(config), ["SessionStart"])
            command = config["SessionStart"][0]["hooks"][0]["command"]
            for disabled in ("0", "1"):
                env = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(plugin), IM_STUPID_OFF=disabled)
                result = subprocess.run(command, shell=True, cwd=temp, env=env, check=True,
                                        text=True, input='{"hook_event_name":"SessionStart"}',
                                        capture_output=True)
                self.assertEqual(result.stderr, "")
                if disabled == "1":
                    self.assertEqual(result.stdout, "")
                else:
                    hook = json.loads(result.stdout)["hookSpecificOutput"]
                    self.assertEqual(hook["hookEventName"], "SessionStart")
                    self.assertIn("im-stupid", hook["additionalContext"])
                    context = hook["additionalContext"]
                    self.assertLess(len(context), 1100)
                    self.assertNotRegex(context, r"(?i)\b(?:aim for|cap [^.]*)\s*\d+\s+words\b")
                    labels = ("Result:", "Scope:", "Proof:", "Next or Question:")
                    for label in labels:
                        self.assertIn(label, context)
                    positions = [context.index(label) for label in labels]
                    self.assertEqual(positions, sorted(positions))
                    scope_guidance = context[positions[1]:positions[2]]
                    self.assertIn("prompt, issue, or plan", scope_guidance)
                    self.assertIn("inferred scope", scope_guidance)
                    self.assertIn("Show Me", context)


if __name__ == "__main__":
    unittest.main()
