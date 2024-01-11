import unittest

from src.health_assistant.config import get_config
from src.health_assistant.data_loader import compute_dataset_summary, load_condition_dataset


class TestDataLoader(unittest.TestCase):
    def setUp(self):
        self.cfg = get_config()

    def test_load_all_three_datasets_and_summaries(self):
        expected = {"diabetes": (768, 8), "heart": (303, 13), "parkinsons": (195, 22)}
        for cond, (rows, cols) in expected.items():
            X, y, feats = load_condition_dataset(cond, self.cfg.dataset_dir)
            self.assertEqual(X.shape, (rows, cols))
            self.assertEqual(len(y), rows)
            self.assertEqual(len(feats), cols)

            summary = compute_dataset_summary(cond, self.cfg.dataset_dir)
            self.assertEqual(summary["rows"], rows)
            self.assertGreater(summary["positive_cases"], 0)


if __name__ == "__main__":
    unittest.main()
