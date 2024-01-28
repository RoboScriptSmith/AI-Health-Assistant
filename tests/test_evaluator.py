import unittest

from src.health_assistant.evaluator import evaluate_all


class TestEvaluator(unittest.TestCase):
    def test_benchmarks_meet_baseline_accuracy_and_f1(self):
        report = evaluate_all()
        self.assertEqual(set(report.keys()), {"diabetes", "heart", "parkinsons"})
        for cond, metrics in report.items():
            self.assertGreaterEqual(metrics["accuracy"], 0.70, msg=f"{cond} accuracy too low")
            self.assertGreaterEqual(metrics["f1"], 0.55, msg=f"{cond} f1 too low")


if __name__ == "__main__":
    unittest.main()
