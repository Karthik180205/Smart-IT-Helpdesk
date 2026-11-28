
import unittest

from helpdesk_ai_assistant import classify_issue, helpdesk_agent


class TestHelpdeskAssistant(unittest.TestCase):

    def test_network_classification(self):
        self.assertEqual(
            classify_issue("My internet is not working"),
            "Network"
        )

    def test_access_classification(self):
        self.assertEqual(
            classify_issue("My account is locked"),
            "Access"
        )

    def test_hardware_classification(self):
        self.assertEqual(
            classify_issue("My laptop is overheating"),
            "Hardware"
        )

    def test_unknown_classification(self):
        self.assertEqual(
            classify_issue("My printer is not working"),
            "Unknown"
        )

    def test_network_guidance(self):
        result = helpdesk_agent("My Wi-Fi is not working")
        self.assertEqual(result["category"], "Network")
        self.assertEqual(result["status"], "Guidance Found")

    def test_unknown_issue_escalation(self):
        result = helpdesk_agent("My printer is not working")
        self.assertEqual(result["status"], "Escalation Required")


if __name__ == "__main__":
    unittest.main()
