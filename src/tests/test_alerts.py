import unittest
from src.alerts.notifier import Notifier

class TestNotifier(unittest.TestCase):

    def setUp(self):
        self.notifier = Notifier()

    def test_send_alert_speed_difference(self):
        alert_message = self.notifier.send_alert(speed_difference=15)
        self.assertEqual(alert_message, "Alert: Speed difference detected! Please check your speed.")

    def test_send_alert_unsafe_condition(self):
        alert_message = self.notifier.send_alert(unsafe_condition=True)
        self.assertEqual(alert_message, "Alert: Unsafe driving condition detected! Please be cautious.")

    def test_no_alert(self):
        alert_message = self.notifier.send_alert(speed_difference=0, unsafe_condition=False)
        self.assertIsNone(alert_message)

if __name__ == '__main__':
    unittest.main()