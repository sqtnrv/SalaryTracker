import unittest
from app import build_expense_dataframe, create_donut_chart


class BudgetTests(unittest.TestCase):
    def test_no_spending(self):
        df, total = build_expense_dataframe(5000, {"Rent": 0.0})
        self.assertEqual(total, 0)
        self.assertEqual(df.percentage.sum(), 0)

    def test_positive_balance(self):
        df, total = build_expense_dataframe(5000, {"Food": 500, "Rent": 1500})
        self.assertEqual(list(df.percentage), [75.0, 25.0])
        self.assertEqual(sum(create_donut_chart(df, total, 5000).data[0].values), 5000)

    def test_deficit_is_not_an_extra_expense(self):
        df, total = build_expense_dataframe(1000, {"Rent": 1200})
        self.assertEqual(sum(create_donut_chart(df, total, 1000).data[0].values), 1200)
