import unittest

from classifier import classify_task


class TestClassifier(unittest.TestCase):
    def test_classify_web(self):
        result = classify_task("SQL injection login page")
        self.assertEqual(result["type"], "Web")
        self.assertGreater(result["confidence"], 0.5)

    def test_classify_crypto(self):
        result = classify_task("RSA encrypted message")
        self.assertEqual(result["type"], "Crypto")

    def test_classify_misc(self):
        result = classify_task("pcap network traffic analysis")
        self.assertEqual(result["type"], "Misc")

    def test_classify_mixed_or_low_confidence(self):
        result = classify_task("RSA login encryption")
        self.assertTrue(result["ambiguous"] or result["confidence"] < 0.6)


if __name__ == "__main__":
    unittest.main()
