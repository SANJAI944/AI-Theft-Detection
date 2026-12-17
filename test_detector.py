import unittest
from unittest.mock import Mock, patch

import detector


class MonitorTests(unittest.TestCase):
    def test_empty_scene(self):
        self.assertFalse(detector.alert_due(False, None, 0))

    def test_first_person_and_cooldown(self):
        self.assertTrue(detector.alert_due(True, None, 0))
        self.assertFalse(detector.alert_due(True, 0, 119))
        self.assertTrue(detector.alert_due(True, 0, 120))

    def test_photo_delivery(self):
        client = Mock()
        client.post.return_value.json.return_value = {"ok": True}
        with patch.dict("sys.modules", {"requests": client}):
            self.assertTrue(detector.send_photo("test", "chat", b"photo"))
            client.post.return_value.ok = False
            self.assertFalse(detector.send_photo("test", "chat", b"photo"))

    def test_timeout(self):
        client = Mock(RequestException=TimeoutError)
        client.post.side_effect = TimeoutError()
        with patch.dict("sys.modules", {"requests": client}):
            self.assertFalse(detector.send_photo("test", "chat", b"photo"))
