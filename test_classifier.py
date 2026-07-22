import unittest

from classifier import classify_task


class TestClassifier(unittest.TestCase):
    def test_classify_web(self):
        self.assertEqual(classify_task("这个网页登录有sql注入"), "Web")

    def test_classify_crypto(self):
        self.assertEqual(classify_task("帮我解密这段rsa cipher"), "Crypto")

    def test_classify_misc(self):
        self.assertEqual(classify_task("给了一个pcap流量文件"), "Misc")

    def test_classify_unknown(self):
        self.assertEqual(classify_task("请分析这个挑战"), "Unknown")


if __name__ == "__main__":
    unittest.main()
