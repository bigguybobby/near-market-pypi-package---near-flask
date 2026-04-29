import base64
import hashlib
import hmac
import unittest

from near_flask.accounts import is_valid_near_account, normalize_account_id, parse_account_header
from near_flask.auth import verify_signed_message_payload
from near_flask.extension import NearFlask


class NearFlaskTests(unittest.TestCase):
    def test_account_validation(self):
        self.assertEqual(normalize_account_id(" Alice.NEAR "), "alice.near")
        self.assertTrue(is_valid_near_account("alice.near"))
        self.assertTrue(is_valid_near_account("a" * 64))
        self.assertFalse(is_valid_near_account("bad..near"))
        self.assertFalse(is_valid_near_account("bad_account!"))

    def test_header_parsing(self):
        self.assertEqual(parse_account_header({"X-NEAR-Account-ID": "bob.near"}), "bob.near")
        self.assertIsNone(parse_account_header({}))
        with self.assertRaises(ValueError):
            parse_account_header({"X-NEAR-Account-ID": "bad..near"})

    def test_signed_payload(self):
        payload = b'{"account_id":"alice.near"}'
        sig = base64.b64encode(hmac.new(b"secret", payload, hashlib.sha256).digest()).decode()
        self.assertTrue(verify_signed_message_payload(payload, sig, "secret"))
        self.assertFalse(verify_signed_message_payload(payload, sig, "wrong"))

    def test_extension_pure_context(self):
        ext = NearFlask(header_name="X-Test-Near")
        self.assertEqual(ext.account_context({"X-Test-Near": "carol.near"}), "carol.near")


if __name__ == "__main__":
    unittest.main()
