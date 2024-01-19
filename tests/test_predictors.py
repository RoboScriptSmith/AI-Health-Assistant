import unittest

from src.health_assistant.config import get_config
from src.health_assistant.predictors import DualModelRegistry


class TestPredictors(unittest.TestCase):
    def setUp(self):
        self.registry = DualModelRegistry(get_config())

    def test_predicts_across_all_conditions(self):
        label_d, prob_d, _ = self.registry.predict("diabetes", [6, 178, 72, 35, 160, 34.5, 0.72, 49])
        self.assertIn(label_d, (0, 1))
        self.assertGreaterEqual(prob_d, 0.0)
        self.assertLessEqual(prob_d, 1.0)

        label_h, prob_h, _ = self.registry.predict("heart", [57, 1, 2, 145, 250, 0, 1, 130, 1, 1.8, 1, 1, 2])
        self.assertIn(label_h, (0, 1))
        self.assertGreaterEqual(prob_h, 0.0)

        label_p, prob_p, _ = self.registry.predict(
            "parkinsons",
            [119.99, 157.30, 74.99, 0.0078, 0.00007, 0.0037, 0.0055, 0.011, 0.043, 0.42, 0.021, 0.031, 0.029, 0.065, 0.022, 21.03, 0.41, 0.81, -4.81, 0.26, 2.30, 0.28],
        )
        self.assertIn(label_p, (0, 1))
        self.assertLessEqual(prob_p, 1.0)


    def test_probability_calibration_bounds(self):
        for vec in [[0, 75, 65, 18, 40, 20.0, 0.1, 22], [10, 199, 100, 45, 290, 44.0, 1.8, 65]]:
            _, prob, _ = self.registry.predict("diabetes", vec)
            self.assertGreaterEqual(prob, 0.0)
            self.assertLessEqual(prob, 1.0)


if __name__ == "__main__":
    unittest.main()
