"""Check amounts alongside labels so sorting cannot move data between categories."""
import unittest

from app import build_expense_dataframe, create_bar_chart, create_pie_chart


class ChartTests(unittest.TestCase):
    def test_category_amounts_survive_chart_sorting(self):
        expenses = {"Transit": 175.50, "Books": 80, "Rent": 1250}
        frame, total = build_expense_dataframe(3000, expenses)
        bar = create_bar_chart(frame, total, 3000).data[0]
        pie = create_pie_chart(frame, total, 3000).data[0]
        self.assertEqual(dict(zip(bar.y, bar.x)), expenses)
        self.assertEqual(list(bar.x), sorted(expenses.values()))
        self.assertEqual(dict(zip(pie.labels, pie.values)), expenses)
        self.assertEqual(sum(pie.values), total)
