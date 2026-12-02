
import unittest
from unittest.mock import patch

from src.analytics.queries import (
    get_selic_variation,
    get_cdi_average,
    get_accumulated_ipca
)


class TestAnalytics(unittest.TestCase):

    @patch("src.analytics.queries.get_indicator_history")
    def test_selic_variation(self, mock_history):
        mock_history.return_value = [
            ("2026-12-01", 0.051660, "diaria"),
            ("2026-12-02", 0.050788, "diaria")
        ]

        result = get_selic_variation()

        self.assertAlmostEqual(result["variacao"], -0.000872, places=6)

    @patch("src.analytics.queries.get_indicator_history")
    def test_cdi_average(self, mock_history):
        mock_history.return_value = [
            ("2026-12-01", 0.050, "diaria"),
            ("2026-12-02", 0.052, "diaria"),
            ("2026-12-03", 0.054, "diaria")
        ]

        result = get_cdi_average()

        self.assertAlmostEqual(result["media"], 0.052, places=6)

    @patch("src.analytics.queries.get_indicator_history")
    def test_accumulated_ipca(self, mock_history):
        mock_history.return_value = [
            ("2026-10-01", -0.32, "mensal"),
            ("2026-11-01", 0.30, "mensal"),
            ("2026-12-01", 0.14, "mensal")
        ]

        result = get_accumulated_ipca()

        self.assertAlmostEqual(
            result["ipca_acumulado"],
            0.11901,
            places=3
        )


if __name__ == "__main__":
    unittest.main()
