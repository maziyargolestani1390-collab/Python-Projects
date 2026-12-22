import importlib.util
import math
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(name, relative_path):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


calculator = load_module(
    "calculator",
    "01_Beginner/01_Tkinter_Calculator/main.py",
)
costpro = load_module(
    "costpro",
    "02_Intermediate/08_COSTPRO_Industrial_Cost_Accounting/main.py",
)


class CalculatorTests(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(calculator.safe_calculate("2 + 3 * 4"), 14)
        self.assertEqual(calculator.safe_calculate("(8 - 2) / 3"), 2)

    def test_rejects_python_execution(self):
        with self.assertRaises(ValueError):
            calculator.safe_calculate("__import__('os').system('echo unsafe')")

    def test_rejects_non_finite_and_extreme_numbers(self):
        with self.assertRaises(ValueError):
            calculator.safe_calculate("1e999")
        with self.assertRaises(ValueError):
            calculator.safe_calculate("9 ** 11")

    def test_rejects_overly_complex_expression(self):
        with self.assertRaises(ValueError):
            calculator.safe_calculate("+".join(["1"] * 60))


class CostProTests(unittest.TestCase):
    def test_job_cost_calculation(self):
        result = costpro.calculate_job({
            "order_no": "JOB-001",
            "product": "Widget",
            "quantity": "10",
            "material": "1000",
            "hours": "5",
            "wage_rate": "100",
            "overhead_rate": "50",
            "other_overhead": "100",
            "selling_price": "200",
        })
        self.assertAlmostEqual(result["total_cost"], 1850)
        self.assertAlmostEqual(result["unit_cost"], 185)
        self.assertAlmostEqual(result["total_profit"], 150)

    def test_weighted_average_process_costing(self):
        result = costpro.calculate_process({
            "batch_no": "BATCH-001",
            "product": "Widget",
            "beginning_units": "10",
            "started_units": "90",
            "completed_units": "80",
            "ending_units": "20",
            "beginning_material": "100",
            "beginning_conversion": "100",
            "added_material": "900",
            "added_conversion": "900",
            "material_pct": "100",
            "conversion_pct": "50",
        })
        self.assertAlmostEqual(result["total_cost"], 2000)
        self.assertAlmostEqual(
            result["completed_cost"] + result["ending_wip_cost"],
            result["total_cost"],
            places=2,
        )

    def test_rejects_unbalanced_units(self):
        values = {
            "batch_no": "BATCH-002",
            "product": "Widget",
            "beginning_units": "10",
            "started_units": "90",
            "completed_units": "79",
            "ending_units": "20",
            "beginning_material": "100",
            "beginning_conversion": "100",
            "added_material": "900",
            "added_conversion": "900",
            "material_pct": "100",
            "conversion_pct": "50",
        }
        with self.assertRaises(ValueError):
            costpro.calculate_process(values)

    def test_rejects_values_outside_storage_range(self):
        with self.assertRaises(ValueError):
            costpro.parse_number("1e400", "test value")


if __name__ == "__main__":
    unittest.main()
