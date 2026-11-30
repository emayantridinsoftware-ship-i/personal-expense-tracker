"""Streamlit dashboard for the Personal Expense Tracker."""

from datetime import date, timedelta

import pandas as pd
import plotly.express as px
import streamlit as st


COLORS = {
    "background": "#0B1120",
    "surface": "#111827",
    "card": "#172033",
    "border": "#263244",
    "accent": "#60A5FA",
    "income": "#34D399",
    "expense": "#FB7185",
    "warning": "#FBBF24",
    "text": "#E5E7EB",
    "muted": "#9CA3AF",
}

NAVIGATION_ITEMS = [
    "Dashboard",
    "User Profile",
    "Income",
    "Expenses",
    "Budget",
    "Transactions",
    "Reports",
]

SPENDING_BY_CATEGORY = [
    {"Category": "Food", "Amount": 6_200},
    {"Category": "Transport", "Amount": 2_500},
    {"Category": "Utilities", "Amount": 2_800},
    {"Category": "Shopping", "Amount": 4_200},
    {"Category": "Entertainment", "Amount": 2_800},
]


def _apply_dashboard_styles() -> None:
    """Apply the dashboard's dark fintech color system."""
    st.markdown(
        """
        <style>
        :root {
            color-scheme: dark;
        }

        .stApp,
        [data-testid="stAppViewContainer"] {
            background: #0B1120;
            color: #E5E7EB;
        }

        [data-testid="stHeader"] {
            background: rgba(11, 17, 32, 0.92);
        }

        [data-testid="stSidebar"] {
            background: #111827;
            border-right: 1px solid #263244;
        }

        .block-container {
            max-width: 1560px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3, h4 {
            color: #E5E7EB;
            letter-spacing: -0.02em;
        }

        [data-testid="stMarkdownContainer"] p,
        [data-testid="stCaptionContainer"] {
            color: #9CA3AF;
        }

        .st-key-kpi-income,
        .st-key-kpi-expenses,
        .st-key-kpi-balance,
        .st-key-kpi-budget {
            min-height: 122px;
            padding: 1rem 1.1rem;
            background: #111827;
            border: 1px solid #263244;
            border-radius: 14px;
        }

        .st-key-kpi-income {
            border-top: 2px solid #34D399;
        }

        .st-key-kpi-expenses {
            border-top: 2px solid #FB7185;
        }

        .st-key-kpi-balance {
            border-top: 2px solid #60A5FA;
        }

        .st-key-kpi-budget {
            border-top: 2px solid #FBBF24;
        }

        [data-testid="stMetricLabel"] p {
            color: #9CA3AF;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.08em;
        }

        [data-testid="stMetricValue"] {
            color: #E5E7EB;
            font-size: 1.7rem;
            font-weight: 700;
        }

        .st-key-kpi-income [data-testid="stMetricValue"],
        .st-key-budget-income [data-testid="stMetricValue"] {
            color: #34D399;
        }

        .st-key-kpi-expenses [data-testid="stMetricValue"],
        .st-key-budget-spent [data-testid="stMetricValue"] {
            color: #FB7185;
        }

        .st-key-kpi-balance [data-testid="stMetricValue"] {
            color: #60A5FA;
        }

        .st-key-kpi-budget [data-testid="stMetricValue"],
        .st-key-budget-remaining [data-testid="stMetricValue"] {
            color: #FBBF24;
        }

        .st-key-budget-overview-panel,
        .st-key-spending-chart,
        .st-key-financial-chart,
        .st-key-transaction-table,
        .st-key-quick-actions {
            padding: 1.1rem 1.25rem;
            background: #111827;
            border: 1px solid #263244;
            border-radius: 14px;
        }

        .st-key-demo-indicator {
            padding: 0.45rem 0.75rem;
            background: #172033;
            border: 1px solid #263244;
            border-radius: 999px;
            color: #60A5FA;
            font-size: 0.78rem;
            font-weight: 600;
        }

        .stButton > button {
            min-height: 2.8rem;
            background: #172033;
            border: 1px solid #263244;
            border-radius: 9px;
            color: #E5E7EB;
            transition: border-color 120ms ease, color 120ms ease;
        }

        .stButton > button:hover {
            border-color: #60A5FA;
            color: #60A5FA;
        }

        [data-testid="stDataFrame"] {
            border: 1px solid #263244;
            border-radius: 10px;
        }

        [data-testid="stProgressBar"] > div > div {
            background-color: #34D399;
        }

        hr {
            border-color: #263244;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _build_spending_chart():
    """Create an interactive sample breakdown of monthly expenses."""
    spending_frame = pd.DataFrame(SPENDING_BY_CATEGORY)
    figure = px.pie(
        spending_frame,
        names="Category",
        values="Amount",
        hole=0.68,
        color_discrete_sequence=[
            COLORS["accent"],
            COLORS["income"],
            COLORS["warning"],
            COLORS["expense"],
            "#A78BFA",
        ],
    )
    figure.update_traces(
        textinfo="percent",
        textposition="inside",
        marker={"line": {"color": COLORS["surface"], "width": 2}},
        hovertemplate="%{label}<br>₹%{value:,.0f} (%{percent})<extra></extra>",
    )
    figure.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0, 0, 0, 0)",
        plot_bgcolor="rgba(0, 0, 0, 0)",
        font={"color": COLORS["text"]},
        legend={"orientation": "h", "y": -0.12},
        margin={"l": 8, "r": 8, "t": 8, "b": 8},
        height=330,
        showlegend=True,
    )
    return figure


def _build_financial_chart():
    """Create an interactive sample comparison of income and expenses."""
    financial_frame = pd.DataFrame(
        [
            {"Type": "Income", "Amount": 50_000},
            {"Type": "Expenses", "Amount": 18_500},
        ]
    )
    figure = px.bar(
        financial_frame,
        x="Type",
        y="Amount",
        color="Type",
        color_discrete_map={
            "Income": COLORS["income"],
            "Expenses": COLORS["expense"],
        },
        text_auto=".2s",
    )
    figure.update_traces(
        texttemplate="₹%{y:,.0f}",
        textposition="outside",
        cliponaxis=False,
        hovertemplate="%{x}<br>₹%{y:,.0f}<extra></extra>",
    )
    figure.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0, 0, 0, 0)",
        plot_bgcolor="rgba(0, 0, 0, 0)",
        font={"color": COLORS["text"]},
        showlegend=False,
        margin={"l": 8, "r": 18, "t": 18, "b": 8},
        height=330,
        xaxis_title=None,
        yaxis_title=None,
        yaxis={"gridcolor": COLORS["border"], "rangemode": "tozero"},
    )
    return figure


def _build_transactions_frame() -> pd.DataFrame:
    """Return a small, clearly illustrative set of recent transactions."""
    today = date.today()
    transactions = [
        {
            "Date": today - timedelta(days=0),
            "Description": "Monthly salary",
            "Category": "Salary",
            "Type": "Income",
            "Amount": 50_000,
        },
        {
            "Date": today - timedelta(days=1),
            "Description": "Grocery market",
            "Category": "Food",
            "Type": "Expense",
            "Amount": 2_350,
        },
        {
            "Date": today - timedelta(days=3),
            "Description": "Electricity bill",
            "Category": "Utilities",
            "Type": "Expense",
            "Amount": 1_800,
        },
        {
            "Date": today - timedelta(days=5),
            "Description": "Coffee & lunch",
            "Category": "Dining",
            "Type": "Expense",
            "Amount": 650,
        },
    ]
    return pd.DataFrame(transactions)


def _render_dashboard() -> None:
    """Render the dashboard from static sample values."""
    st.title("PERSONAL EXPENSE TRACKER")
    st.caption("Personal Finance & Budget Management")

    period_column, demo_column = st.columns([1, 1])
    with period_column:
        st.markdown(f"**REPORTING PERIOD**  ·  {date.today():%B %Y}")
    with demo_column:
        with st.container(key="demo-indicator"):
            st.markdown("DEMO DATA  ·  SAMPLE VALUES")

    st.subheader("Financial overview")
    kpi_columns = st.columns(4, gap="medium")
    kpi_cards = [
        ("income", "TOTAL INCOME", "₹50,000"),
        ("expenses", "TOTAL EXPENSES", "₹18,500"),
        ("balance", "AVAILABLE BALANCE", "₹31,500"),
        ("budget", "BUDGET UTILIZATION", "74%"),
    ]
    for column, (key, label, value) in zip(kpi_columns, kpi_cards):
        with column:
            with st.container(key=f"kpi-{key}"):
                st.metric(label, value)

    st.subheader("Budget overview")
    with st.container(key="budget-overview-panel"):
        budget_columns = st.columns(3, gap="medium")
        budget_metrics = [
            ("income", "Monthly budget", "₹25,000"),
            ("spent", "Amount spent", "₹18,500"),
            ("remaining", "Remaining budget", "₹6,500"),
        ]
        for column, (key, label, value) in zip(budget_columns, budget_metrics):
            with column:
                with st.container(key=f"budget-{key}"):
                    st.metric(label, value)
        st.progress(0.74, text="74% of the monthly budget used")

    st.subheader("Spending insights")
    spending_column, comparison_column = st.columns(2, gap="large")
    with spending_column:
        with st.container(key="spending-chart"):
            st.markdown("#### Spending by category")
            st.plotly_chart(
                _build_spending_chart(),
                width="stretch",
                config={"displayModeBar": False},
            )
    with comparison_column:
        with st.container(key="financial-chart"):
            st.markdown("#### Income vs. expenses")
            st.plotly_chart(
                _build_financial_chart(),
                width="stretch",
                config={"displayModeBar": False},
            )

    st.subheader("Recent transactions")
    with st.container(key="transaction-table"):
        st.dataframe(
            _build_transactions_frame(),
            column_config={
                "Date": st.column_config.DateColumn(
                    "Date",
                    format="DD MMM YYYY",
                ),
                "Amount": st.column_config.NumberColumn(
                    "Amount",
                    format="₹%,.0f",
                ),
            },
            hide_index=True,
            width="stretch",
        )

    st.subheader("Quick actions")
    with st.container(key="quick-actions"):
        action_columns = st.columns(4, gap="small")
        quick_actions = [
            ("income", "Add Income"),
            ("expense", "Add Expense"),
            ("transactions", "View Transactions"),
            ("budget", "Manage Budget"),
        ]
        for column, (key, label) in zip(action_columns, quick_actions):
            with column:
                if st.button(label, key=f"action-{key}", width="stretch"):
                    st.toast(
                        f"{label} will be available in a future milestone.",
                        icon="ℹ️",
                    )


def main() -> None:
    """Configure the Streamlit page and select the requested section."""
    st.set_page_config(
        page_title="Personal Expense Tracker",
        page_icon="💸",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _apply_dashboard_styles()

    with st.sidebar:
        st.markdown("## PERSONAL FINANCE")
        st.caption("Personal Expense Tracker")
        st.divider()
        selected_page = st.radio(
            "Navigation",
            NAVIGATION_ITEMS,
            label_visibility="collapsed",
        )
        st.divider()
        st.caption("DEMO WORKSPACE · SAMPLE DATA")

    if selected_page == "Dashboard":
        _render_dashboard()
    else:
        st.title(selected_page)
        st.info(
            f"The {selected_page} section is a placeholder for a future milestone."
        )


if __name__ == "__main__":
    main()
