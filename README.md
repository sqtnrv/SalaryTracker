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
