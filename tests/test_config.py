import os
import unittest
from unittest.mock import patch

from src.health_assistant.config import CONDITION_METADATA, get_config


class TestConfig(unittest.TestCase):
    def test_feature_counts_and_env_overrides(self):
        self.assertEqual(len(CONDITION_METADATA["diabetes"]["features"]), 8)
        self.assertEqual(len(CONDITION_METADATA["heart"]["features"]), 13)
        self.assertEqual(len(CONDITION_METADATA["parkinsons"]["features"]), 22)

        with patch.dict(os.environ, {"ENABLE_AUDIT_LOG": "false", "LOG_LEVEL": "debug"}, clear=True):
            cfg = get_config()
        self.assertFalse(cfg.enable_audit_log)
        self.assertEqual(cfg.log_level, "DEBUG")


if __name__ == "__main__":
    unittest.main()
