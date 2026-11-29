import json
import unittest
from pathlib import Path

INTEGRATION = Path(__file__).resolve().parents[1] / "integration/opstend"
CONTRACT = json.loads((INTEGRATION / "network.json").read_text())
NODES, EXTERNAL = "opstend-nodes", "opstend-external"


def rules():
    """Every allowed connection as (from, to, port, when)."""
    return {
        (p["from"], p["to"], port, p.get("when", "always"))
        for p in CONTRACT["policies"]
        for port in p["ports"]
    }


class OpsTendContractTest(unittest.TestCase):
    def test_policies_are_complete_and_use_declared_groups(self):
        for policy in CONTRACT["policies"]:
            self.assertLessEqual(
                set(policy), {"from", "to", "protocol", "ports", "purpose", "when"}
            )
            self.assertIn(policy["from"], CONTRACT["groups"])
            self.assertIn(policy["to"], CONTRACT["groups"])
            self.assertNotEqual(policy["from"], policy["to"])
            self.assertEqual(policy["protocol"], "tcp")
            self.assertTrue(policy["ports"], "a policy without ports would allow everything")
            self.assertTrue(all(0 < port < 65536 for port in policy["ports"]))
            self.assertTrue(policy["purpose"])

    def test_nothing_is_allowed_beyond_this_list(self):
        # A new rule has to be written here too, so widening access is a visible decision.
        self.assertEqual(
            rules(),
            {
                (NODES, EXTERNAL, 22, "onboarding"),
                (EXTERNAL, NODES, 8443, "always"),
                (EXTERNAL, NODES, 47471, "always"),
                (NODES, EXTERNAL, 47471, "always"),
            },
        )

    def test_the_description_names_every_group(self):
        text = (INTEGRATION / "README.md").read_text()
        self.assertIn(EXTERNAL, text)
        self.assertIn("network.json", text)


if __name__ == "__main__":
    unittest.main()
