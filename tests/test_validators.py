import unittest

from src.health_assistant.exceptions import InvalidClinicalInputError
from src.health_assistant.validators import validate_condition_inputs


class TestValidators(unittest.TestCase):
    def test_valid_diabetes_and_out_of_range_rejected(self):
        vec = validate_condition_inputs(
            "diabetes",
            {
                "Pregnancies": 2,
                "Glucose": 120,
                "BloodPressure": 70,
                "SkinThickness": 22,
                "Insulin": 85,
                "BMI": 28.5,
                "DiabetesPedigreeFunction": 0.45,
                "Age": 34,
            },
        )
        self.assertEqual(len(vec), 8)
        with self.assertRaises(InvalidClinicalInputError):
            validate_condition_inputs("diabetes", {"Pregnancies": 99})
        with self.assertRaises(InvalidClinicalInputError):
            validate_condition_inputs("diabetes", {
                "Pregnancies": 1, "Glucose": float("nan"), "BloodPressure": 70,
                "SkinThickness": 20, "Insulin": 80, "BMI": 25,
                "DiabetesPedigreeFunction": 0.5, "Age": 30,
            })


if __name__ == "__main__":
    unittest.main()
