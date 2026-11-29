import json
import unittest
from pathlib import Path

CONTRACT = json.loads(
    (Path(__file__).resolve().parents[1] / "integration/opstend/network.json").read_text()
)


class OpsTendContractTest(unittest.TestCase):
    def test_only_declared_groups_and_tcp_ports(self):
        for policy in CONTRACT["policies"]:
            self.assertIn(policy["from"], CONTRACT["groups"])
            self.assertIn(policy["to"], CONTRACT["groups"])
            self.assertEqual(policy["protocol"], "tcp")
            self.assertTrue(policy["purpose"])

    def test_external_hosts_reach_only_opstend_ports_at_home(self):
        inbound = {
            port
            for policy in CONTRACT["policies"]
            if policy["from"] == "opstend-external"
            for port in policy["ports"]
        }
        self.assertEqual(inbound, {8443, 47471})

    def test_ssh_is_only_used_to_install(self):
        for policy in CONTRACT["policies"]:
            if 22 in policy["ports"]:
                self.assertEqual((policy["from"], policy["when"]), ("opstend-nodes", "onboarding"))


if __name__ == "__main__":
    unittest.main()
