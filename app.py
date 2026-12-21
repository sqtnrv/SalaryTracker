"""
Salary Budget Tracker - Streamlit App
=====================================
Interactive web app to track salary allocation across expense categories
with real-time visuals. All amounts in Dirham (MAD).

Author: Biaa Aissam-Eddine
"""

from typing import Dict, List, Tuple

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

CURRENCY: str = "MAD"

# Default expense categories (user can edit amounts in the UI)
DEFAULT_CATEGORIES: List[str] = [
    "Rent",
    "Electricity",
    "Water",
    "Food",
    "Transport",
    "Internet & Phone",
    "Insurance",
    "Subscriptions",
    "Other",
]


def build_expense_dataframe(
    salary: float, expenses: Dict[str, float]
) -> Tuple[pd.DataFrame, float]:
    """
    Build a DataFrame with expense categories and amounts (in Dirham).

    Args:
        salary: Monthly salary/income.
        expenses: Dictionary mapping category names to amounts in MAD.

    Returns:
        Tuple of (DataFrame with category, amount, percentage), total_expenses.
    """
    total_expenses = sum(expenses.values())

    df = (
        pd.DataFrame(list(expenses.items()), columns=["category", "amount"])
        .sort_values("amount", ascending=False)
        .reset_index(drop=True)
    )
    df["percentage"] = (
        (df["amount"] / total_expenses * 100).round(1) if total_expenses > 0 else 0.0
    )

    return df, total_expenses


def create_pie_chart(
    df: pd.DataFrame, total_expenses: float, salary: float
) -> go.Figure:
    """Pie chart showing expense distribution in Dirham (MAD)."""
    fig = px.pie(
        df,
        values="amount",
        names="category",
        hole=0,
        title=f"Where Your Salary Goes<br><sub>Total Expenses: {total_expenses:,.0f} {CURRENCY} | Salary: {salary:,.0f} {CURRENCY}</sub>",
    )
    fig.update_traces(
        textinfo="label+value",
        texttemplate="%{label}<br>%{value:,.0f} " + CURRENCY,
        hovertemplate="<b>%{label}</b><br>Amount: %{value:,.0f} " + CURRENCY + "<extra></extra>",
    )
    fig.update_layout(showlegend=True, height=450)
    return fig


def create_bar_chart(
    df: pd.DataFrame, total_expenses: float, salary: float
) -> go.Figure:
    """Horizontal bar chart comparing expense categories in Dirham (MAD)."""
    df_sorted = df.sort_values("amount", ascending=True)
    fig = px.bar(
        df_sorted,
        x="amount",
        y="category",
        orientation="h",
        title=f"Expense Breakdown by Category<br><sub>Salary: {salary:,.0f} {CURRENCY} | Spent: {total_expenses:,.0f} {CURRENCY}</sub>",
        text_auto=",.0f",
    )
    fig.update_traces(
        texttemplate="%{x:,.0f} " + CURRENCY,
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Amount: %{x:,.0f} " + CURRENCY + "<extra></extra>",
    )
    fig.update_layout(
        xaxis_title=f"Amount ({CURRENCY})",
        yaxis_title="",
        height=450,
        showlegend=False,
    )
    return fig


def create_donut_chart(
    df: pd.DataFrame, total_expenses: float, salary: float
) -> go.Figure:
    """Donut chart with savings in the center; all values in Dirham (MAD)."""
    savings = salary - total_expenses
    all_amounts = list(df["amount"])
    all_labels = list(df["category"])

    if savings > 0:
        all_amounts.append(savings)
        all_labels.append("Savings")

    colors = px.colors.qualitative.Set3
    if savings > 0 and len(all_amounts) > 0:
        colors = list(colors)[: len(all_amounts)]
        colors[-1] = "#33cc66"  # Green for savings
    else:
        colors = colors[: len(all_amounts)]

    fig = go.Figure(
        data=[
            go.Pie(
                values=all_amounts,
                labels=all_labels,
                hole=0.5,
                textinfo="label+value",
                texttemplate="%{label}<br>%{value:,.0f} " + CURRENCY,
                hovertemplate="<b>%{label}</b><br>Amount: %{value:,.0f} "
                + CURRENCY
                + "<extra></extra>",
                marker=dict(colors=colors),
            )
        ]
    )

    center_label = "Savings" if savings >= 0 else "Over budget"
    fig.add_annotation(
        text=f"<b>{center_label}</b><br>{abs(savings):,.0f}<br>{CURRENCY}",
        x=0.5,
        y=0.5,
        font=dict(size=16, color="black"),
        showarrow=False,
    )

    fig.update_layout(
        title=f"Salary Allocation Overview<br><sub>Salary: {salary:,.0f} {CURRENCY}</sub>",
        height=450,
        showlegend=True,
    )
    return fig


def main() -> None:
    """Run the Streamlit salary budget tracker app."""
    st.set_page_config(
        page_title="Salary Budget Tracker",
        page_icon="💰",
        layout="wide",
    )

    st.title("💰 Salary Budget Tracker")
    st.caption(
        "Track where your money goes. All amounts in **Dirham (MAD)**. "
        "Adjust your salary and expenses below to see real-time updates."
    )

    # ===== Sidebar: Inputs =====
    with st.sidebar:
        st.header("📊 Your Budget")

        salary: float = st.number_input(
            label="Net Monthly Salary (MAD)",
            min_value=0.0,
            value=5000.0,
            step=500.0,
            format="%.2f",
            help="Your take-home salary per month.",
        )

        st.markdown("---")
        st.subheader("Monthly Expenses (MAD)")

        expenses: Dict[str, float] = {}
        for category in DEFAULT_CATEGORIES:
            default_val = 0.0
            if category == "Rent":
                default_val = 1200.0
            elif category == "Food":
                default_val = 450.0
            elif category == "Transport":
                default_val = 150.0
            elif category == "Insurance":
                default_val = 120.0
            elif category == "Electricity":
                default_val = 80.0
            elif category == "Internet & Phone":
                default_val = 60.0
            elif category == "Subscriptions":
                default_val = 50.0
            elif category == "Water":
                default_val = 40.0
            elif category == "Other":
                default_val = 200.0

            expenses[category] = st.number_input(
                label=category,
                min_value=0.0,
                value=default_val,
                step=50.0,
                format="%.2f",
                key=f"exp_{category}",
            )

        # Optional: add custom category
        st.markdown("---")
        add_custom = st.checkbox("Add custom category", value=False)
        if add_custom:
            custom_name = st.text_input("Category name", value="Savings")
            custom_amount = st.number_input(
                "Amount (MAD)", min_value=0.0, value=0.0, step=50.0, key="custom_amt"
            )
            if custom_name.strip():
                expenses[custom_name.strip()] = custom_amount

    # ===== Main Content =====
    df, total_expenses = build_expense_dataframe(salary, expenses)
    savings = salary - total_expenses
    savings_pct = (savings / salary * 100) if salary > 0 else 0

    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Monthly Salary", f"{salary:,.0f} {CURRENCY}", "")
    with col2:
        st.metric("Total Expenses", f"{total_expenses:,.0f} {CURRENCY}", "")
    with col3:
        st.metric(
            "Savings / Remaining",
            f"{savings:,.0f} {CURRENCY}",
            f"{savings_pct:.1f}% of salary",
        )
    with col4:
        st.metric(
            "Budget Status",
            "✅ On track" if savings >= 0 else "⚠️ Over budget",
            "",
        )

    if savings < 0:
        st.error(
            f"You are **{abs(savings):,.0f} {CURRENCY}** over budget. "
            "Consider reducing expenses or increasing income."
        )
    elif savings > 0:
        st.success(
            f"You have **{savings:,.0f} {CURRENCY}** ({savings_pct:.1f}% of salary) "
            "remaining. Great job!"
        )

    st.markdown("---")

    # Summary table
    st.header("Expense Breakdown")
    df_display = df.copy()
    df_display["Amount (MAD)"] = df_display["amount"].apply(lambda x: f"{x:,.0f}")
    df_display["% of Expenses"] = df_display["percentage"].apply(lambda x: f"{x:.1f}%")
    st.dataframe(
        df_display[["category", "Amount (MAD)", "% of Expenses"]].rename(
            columns={"category": "Category"}
        ),
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("---")
    st.header("Visualizations")
    st.caption("The table above lists each expense category and amount. The balance is shown under Savings / Remaining.")

    if salary <= 0 and total_expenses <= 0:
        st.info("Enter your salary and expenses in the sidebar to see charts.")
    else:
        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            st.plotly_chart(
                create_pie_chart(df, total_expenses, salary),
                use_container_width=True,
            )
            st.plotly_chart(
                create_donut_chart(df, total_expenses, salary),
                use_container_width=True,
            )

        with chart_col2:
            st.plotly_chart(
                create_bar_chart(df, total_expenses, salary),
                use_container_width=True,
            )


if __name__ == "__main__":
    main()
