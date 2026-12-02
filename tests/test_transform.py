
import unittest

from src.transform.transform_indicator import transform_indicator


class TestTransformIndicator(unittest.TestCase):

    def test_transform_records(self):
        records = [
            {"data": "2026-12-02", "valor": "0.050788"},
            {"data": "2026-12-01", "valor": "0.051660"}
        ]

        result = transform_indicator(
            records,
            indicator="SELIC",
            periodicity="diaria"
        )

        self.assertEqual(len(result), 2)

        self.assertEqual(
            result[0],
            {
                "indicador": "SELIC",
                "data": "2026-12-01",
                "valor": "0.051660",
                "periodicidade": "diaria"
            }
        )

    def test_records_are_sorted_by_date(self):
        records = [
            {"data": "2026-12-03", "valor": "0.03"},
            {"data": "2026-12-01", "valor": "0.01"},
            {"data": "2026-12-02", "valor": "0.02"}
        ]

        result = transform_indicator(
            records,
            indicator="CDI",
            periodicity="diaria"
        )

        dates = [record["data"] for record in result]

        self.assertEqual(
            dates,
            ["2026-12-01", "2026-12-02", "2026-12-03"]
        )

    def test_empty_records(self):
        result = transform_indicator(
            [],
            indicator="IPCA",
            periodicity="mensal"
        )

        self.assertEqual(result, [])

    def test_indicator_and_periodicity(self):
        records = [
            {"data": "2026-10-01", "valor": "0.14"}
        ]

        result = transform_indicator(
            records,
            indicator="IPCA",
            periodicity="mensal"
        )

        self.assertEqual(result[0]["indicador"], "IPCA")
        self.assertEqual(result[0]["periodicidade"], "mensal")


if __name__ == "__main__":
    unittest.main()
