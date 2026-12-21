# Salary Tracker

Plan a month in Moroccan dirhams. Enter take-home pay and adjust nine expense categories in the sidebar. The dashboard shows the balance, the share of each expense and how much of the salary remains.

![Dashboard with a sample 5,000 MAD salary and 2,350 MAD in expenses](dashboard.png)

## Run locally

Use Python 3.12 or newer. Run these commands from the repository root.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The example starts with a 5,000 MAD salary. Change rent to 4,500 MAD to see an over-budget month. The deficit appears in the center of the donut chart. Only actual expenses form the slices in this case.

## Verify the calculations

Run `python -m unittest` to check zero expenses, a positive balance and a deficit. Expense percentages use total spending as the denominator. The savings rate uses income.

Built with Streamlit, pandas and Plotly. Values live in the active session. There is no bank connection or account database.

## Try a break-even month

Keep the default expenses and change only **Net Monthly Salary**. The nine expense categories add up to 2,350 MAD.

| Salary (MAD) | Remaining (MAD) | What to look for |
| ---: | ---: | --- |
| 5,000 | 2,650 | Savings appear as a separate slice. |
| 2,350 | 0 | The status stays on track and the savings slice disappears. |
| 2,000 | −350 | The warning shows a 350 MAD deficit. The table still totals 2,350 MAD. |

For a month without income, read the remaining amount in MAD. The percentage display falls back to zero when income is zero.
