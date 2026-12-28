import importlib.util
import json
import pathlib
import unittest
from unittest.mock import patch

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "docker" / "turn_credentials.py"
SPEC = importlib.util.spec_from_file_location("turn_credentials", MODULE_PATH)
turn_credentials = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(turn_credentials)


class FakeResponse:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass

    def read(self, _limit):
        return json.dumps({"iceServers": [
            {"urls": ["stun:stun.cloudflare.com:3478"]},
            {"urls": ["turn:turn.cloudflare.com:3478?transport=udp"],
             "username": "temporary-user", "credential": "temporary-password"},
        ]}).encode()


class TurnCredentialsTests(unittest.TestCase):
    def test_unconfigured_service_returns_stun_only(self):
        result = turn_credentials.get_ice_servers("", "")
        self.assertFalse(result["turnConfigured"])
        self.assertEqual(result["iceServers"], turn_credentials.STUN_ONLY["iceServers"])

    def test_uses_key_only_for_cloudflare_request(self):
        with patch.object(turn_credentials, "urlopen", return_value=FakeResponse()) as request_call:
            result = turn_credentials.get_ice_servers("test-key", "test-secret")
        request = request_call.call_args.args[0]
        self.assertEqual(request.get_method(), "POST")
        self.assertIn("/keys/test-key/credentials/generate-ice-servers", request.full_url)
        self.assertEqual(request.get_header("Authorization"), "Bearer test-secret")
        self.assertEqual(request.get_header("User-agent"), "SyncMeet-Lab3-TURN/1.0")
        self.assertEqual(json.loads(request.data), {"ttl": 7200})
        self.assertTrue(result["turnConfigured"])
        self.assertEqual(result["iceServers"][1]["credential"], "temporary-password")

    def test_partial_key_is_rejected(self):
        with self.assertRaises(ValueError):
            turn_credentials.get_ice_servers("test-key", "")


if __name__ == "__main__":
    unittest.main()
