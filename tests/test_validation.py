
import unittest

from src.validation.validate_indicator import validate_indicator


class TestValidateIndicator(unittest.TestCase):

    def test_valid_record(self):
        records = [
            {"data": "01/12/2026", "valor": "0.050788"}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 0)

    def test_invalid_date_format(self):
        records = [
            {"data": "2026-12-01", "valor": "0.050788"}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 0)
        self.assertIn(
            "Formato de data inválido.",
            rejected[0]["motivos"]
        )

    def test_future_date(self):
        records = [
            {"data": "31/12/2099", "valor": "0.050788"}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 0)
        self.assertIn("Data futura.", rejected[0]["motivos"])

    def test_negative_value_not_allowed(self):
        records = [
            {"data": "01/12/2026", "valor": "-0.32"}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 0)
        self.assertIn(
            "Valor deve ser positivo.",
            rejected[0]["motivos"]
        )

    def test_negative_value_allowed(self):
        records = [
            {"data": "01/12/2026", "valor": "-0.32"}
        ]

        valid, rejected = validate_indicator(
            records,
            allow_negative=True
        )

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 0)

    def test_duplicate_date(self):
        records = [
            {"data": "01/12/2026", "valor": "0.10"},
            {"data": "01/12/2026", "valor": "0.20"}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)
        self.assertIn(
            "Data duplicada.",
            rejected[0]["motivos"]
        )

    def test_missing_value(self):
        records = [
            {"data": "01/12/2026", "valor": ""}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 0)
        self.assertIn(
            "Valor não informado.",
            rejected[0]["motivos"]
        )

    def test_non_numeric_value(self):
        records = [
            {"data": "01/12/2026", "valor": "abc"}
        ]

        valid, rejected = validate_indicator(records)

        self.assertEqual(len(valid), 0)
        self.assertIn(
            "Valor não numérico.",
            rejected[0]["motivos"]
        )


if __name__ == "__main__":
    unittest.main()
