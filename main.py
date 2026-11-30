"""Entry point for the Personal Expense Tracker dashboard."""

from datetime import date

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Grid, Horizontal, Vertical
from textual.events import Resize
from textual.widgets import Button, DataTable, ProgressBar, Static


class ExpenseTrackerApp(App[None]):
    """Display the PETBMS dashboard with sample data and placeholder actions."""

    CSS = """
    Screen {
        background: #0B1120;
        color: #E5E7EB;
    }

    #app-shell {
        height: 1fr;
    }

    #app-header {
        height: 5;
        padding: 1 2;
        background: #111827;
        border-bottom: solid #263244;
    }

    #brand-title {
        color: #E5E7EB;
        text-style: bold;
    }

    #brand-subtitle {
        color: #9CA3AF;
    }

    #header-period {
        width: 1fr;
        color: #9CA3AF;
        content-align: right middle;
    }

    #navigation {
        height: 3;
        padding: 0 2;
        background: #0B1120;
        border-bottom: solid #263244;
    }

    Button.nav-button {
        width: 1fr;
        min-width: 8;
        height: 3;
        padding: 0 1;
        border: none;
        background: #0B1120;
        color: #9CA3AF;
    }

    Button.nav-button:hover {
        background: #172033;
        color: #E5E7EB;
    }

    Button.nav-button:focus {
        background: #172033;
        color: #60A5FA;
        text-style: bold;
    }

    #dashboard-body {
        height: 1fr;
        padding: 1 2;
        overflow-y: auto;
    }

    #welcome-row {
        height: 3;
        margin-bottom: 1;
    }

    #welcome-title {
        color: #E5E7EB;
        text-style: bold;
    }

    #welcome-note {
        width: 1fr;
        color: #9CA3AF;
        content-align: right middle;
    }

    #summary-grid {
        height: 7;
        grid-size: 4;
        grid-columns: 1fr 1fr 1fr 1fr;
        grid-gutter: 1;
    }

    .summary-card {
        height: 7;
        padding: 1 2;
        border: round #263244;
        background: #111827;
    }

    .card-label {
        color: #9CA3AF;
        text-style: bold;
    }

    .card-value {
        margin-top: 1;
        color: #E5E7EB;
        text-style: bold;
    }

    .card-note {
        color: #9CA3AF;
    }

    .income-value {
        color: #34D399;
    }

    .expense-value {
        color: #FB7185;
    }

    .balance-value {
        color: #60A5FA;
    }

    .warning-value {
        color: #FBBF24;
    }

    #middle-row {
        height: 12;
        margin-top: 1;
    }

    .panel {
        padding: 1 2;
        border: round #263244;
        background: #111827;
    }

    #budget-panel {
        width: 2fr;
        height: 12;
        margin-right: 1;
    }

    #quick-actions-panel {
        width: 1fr;
        height: 12;
    }

    .section-title {
        color: #E5E7EB;
        text-style: bold;
    }

    .section-caption {
        color: #9CA3AF;
    }

    #budget-amounts {
        height: 3;
        margin-top: 1;
    }

    .budget-metric {
        width: 1fr;
    }

    .metric-label {
        color: #9CA3AF;
    }

    .metric-value {
        color: #E5E7EB;
        text-style: bold;
    }

    #budget-progress {
        height: 1;
        margin-top: 1;
    }

    ProgressBar > .bar--bar {
        color: #263244;
    }

    ProgressBar > .bar--complete {
        color: #34D399;
    }

    #quick-action-grid {
        height: 7;
        margin-top: 1;
        grid-size: 2;
        grid-columns: 1fr 1fr;
        grid-gutter: 1;
    }

    Button.action-button {
        width: 1fr;
        height: 3;
        padding: 0 1;
        border: solid #263244;
        background: #172033;
        color: #E5E7EB;
    }

    Button.action-button:hover,
    Button.action-button:focus {
        border: solid #60A5FA;
        background: #172033;
        color: #60A5FA;
    }

    #transactions-panel {
        height: 14;
        margin-top: 1;
        padding: 1 2;
        border: round #263244;
        background: #111827;
    }

    #transactions-heading {
        height: 2;
    }

    #transactions-table {
        height: 9;
        margin-top: 1;
        background: #111827;
        color: #E5E7EB;
        border: round #263244;
    }

    DataTable > .datatable--header {
        background: #172033;
        color: #9CA3AF;
        text-style: bold;
    }

    DataTable > .datatable--cursor {
        background: #263244;
        color: #E5E7EB;
    }

    #app-footer {
        height: 1;
        padding: 0 2;
        background: #111827;
        color: #9CA3AF;
        border-top: solid #263244;
    }

    #summary-grid.compact {
        height: 15;
        grid-size: 2;
        grid-columns: 1fr 1fr;
    }

    #middle-row.compact {
        layout: vertical;
        height: auto;
    }

    #middle-row.compact #budget-panel {
        width: 1fr;
        margin-right: 0;
    }

    #middle-row.compact #quick-actions-panel {
        width: 1fr;
    }
    """

    BINDINGS = [
        Binding("1", "navigate('Dashboard')", "Dashboard", show=False),
        Binding("2", "navigate('User Profile')", "User Profile", show=False),
        Binding("3", "navigate('Income')", "Income", show=False),
        Binding("4", "navigate('Expenses')", "Expenses", show=False),
        Binding("5", "navigate('Budget')", "Budget", show=False),
        Binding("6", "navigate('Transactions')", "Transactions", show=False),
        Binding("7", "navigate('Reports')", "Reports", show=False),
        Binding("q", "quit", "Quit", show=False),
    ]

    NAVIGATION = {
        "Dashboard": "nav-dashboard",
        "User Profile": "nav-profile",
        "Income": "nav-income",
        "Expenses": "nav-expenses",
        "Budget": "nav-budget",
        "Transactions": "nav-transactions",
        "Reports": "nav-reports",
    }

    def compose(self) -> ComposeResult:
        """Build the dashboard layout."""
        with Vertical(id="app-shell"):
            with Horizontal(id="app-header"):
                with Vertical():
                    yield Static("PERSONAL EXPENSE TRACKER", id="brand-title")
                    yield Static(
                        "Personal Finance & Budget Management",
                        id="brand-subtitle",
                    )
                yield Static(
                    f"REPORTING PERIOD  ·  {date.today():%d %b %Y}".upper(),
                    id="header-period",
                )

            with Horizontal(id="navigation"):
                for label, button_id in self.NAVIGATION.items():
                    yield Button(label, id=button_id, classes="nav-button")

            with Vertical(id="dashboard-body"):
                with Horizontal(id="welcome-row"):
                    yield Static("OVERVIEW", id="welcome-title")
                    yield Static(
                        "DEMO DATA  ·  SAMPLE VALUES",
                        id="welcome-note",
                    )

                with Grid(id="summary-grid"):
                    yield self._summary_card(
                        "TOTAL INCOME",
                        "₹50,000",
                        "This month",
                        "income-value",
                    )
                    yield self._summary_card(
                        "TOTAL EXPENSES",
                        "₹18,500",
                        "This month",
                        "expense-value",
                    )
                    yield self._summary_card(
                        "AVAILABLE BALANCE",
                        "₹31,500",
                        "Sample balance",
                        "balance-value",
                    )
                    yield self._summary_card(
                        "BUDGET UTILIZATION",
                        "74%",
                        "Monthly budget",
                        "warning-value",
                    )

                with Horizontal(id="middle-row"):
                    with Vertical(id="budget-panel", classes="panel"):
                        yield Static("MONTHLY BUDGET", classes="section-title")
                        yield Static(
                            "Spending progress for this month",
                            classes="section-caption",
                        )
                        with Horizontal(id="budget-amounts"):
                            yield self._budget_metric("BUDGET", "₹25,000")
                            yield self._budget_metric("SPENT", "₹18,500")
                            yield self._budget_metric("REMAINING", "₹6,500")
                        yield ProgressBar(
                            total=100,
                            show_eta=False,
                            id="budget-progress",
                        )

                    with Vertical(id="quick-actions-panel", classes="panel"):
                        yield Static("QUICK ACTIONS", classes="section-title")
                        with Grid(id="quick-action-grid"):
                            yield Button(
                                "Add Income",
                                id="action-income",
                                classes="action-button",
                            )
                            yield Button(
                                "Add Expense",
                                id="action-expense",
                                classes="action-button",
                            )
                            yield Button(
                                "View Transactions",
                                id="action-transactions",
                                classes="action-button",
                            )
                            yield Button(
                                "Manage Budget",
                                id="action-budget",
                                classes="action-button",
                            )

                with Vertical(id="transactions-panel"):
                    with Horizontal(id="transactions-heading"):
                        yield Static(
                            "RECENT TRANSACTIONS",
                            classes="section-title",
                        )
                        yield Static(
                            "LATEST ACTIVITY",
                            classes="section-caption",
                        )
                    yield DataTable(
                        id="transactions-table",
                        cursor_type="row",
                        zebra_stripes=True,
                    )

            yield Static(
                "1–7 NAVIGATE  ·  TAB MOVE FOCUS  ·  ENTER SELECT  ·  Q QUIT",
                id="app-footer",
            )

    @staticmethod
    def _summary_card(
        label: str,
        value: str,
        note: str,
        value_class: str,
    ) -> Vertical:
        """Create a consistently styled financial summary card."""
        return Vertical(
            Static(label, classes="card-label"),
            Static(value, classes=f"card-value {value_class}"),
            Static(note, classes="card-note"),
            classes="summary-card",
        )

    @staticmethod
    def _budget_metric(label: str, value: str) -> Vertical:
        """Create one of the compact budget summary metrics."""
        return Vertical(
            Static(label, classes="metric-label"),
            Static(value, classes="metric-value"),
            classes="budget-metric",
        )

    def on_mount(self) -> None:
        """Populate the table with clearly marked demonstration transactions."""
        self.query_one("#budget-progress", ProgressBar).update(progress=74)
        table = self.query_one("#transactions-table", DataTable)
        table.add_columns("DATE", "DESCRIPTION", "CATEGORY", "TYPE", "AMOUNT")
        table.add_rows(
            [
                (
                    "30 NOV",
                    "Monthly salary",
                    "Salary",
                    "Income",
                    Text("₹50,000", style="#34D399"),
                ),
                (
                    "28 NOV",
                    "Grocery market",
                    "Food",
                    "Expense",
                    Text("₹2,350", style="#FB7185"),
                ),
                (
                    "26 NOV",
                    "Electricity bill",
                    "Utilities",
                    "Expense",
                    Text("₹1,800", style="#FB7185"),
                ),
                (
                    "24 NOV",
                    "Coffee & lunch",
                    "Dining",
                    "Expense",
                    Text("₹650", style="#FB7185"),
                ),
            ]
        )
        self._set_responsive_layout(self.size.width)

    def on_resize(self, event: Resize) -> None:
        """Stack dashboard panels when the terminal is narrow."""
        self._set_responsive_layout(event.size.width)

    def _set_responsive_layout(self, width: int) -> None:
        is_compact = width < 100
        summary_grid = self.query_one("#summary-grid", Grid)
        middle_row = self.query_one("#middle-row", Horizontal)

        if is_compact:
            summary_grid.add_class("compact")
            middle_row.add_class("compact")
        else:
            summary_grid.remove_class("compact")
            middle_row.remove_class("compact")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Show an informative placeholder when a dashboard control is used."""
        button_id = event.button.id or ""

        if button_id in self.NAVIGATION.values():
            section = next(
                name for name, nav_id in self.NAVIGATION.items()
                if nav_id == button_id
            )
            self._notify_navigation(section)
            return

        action_names = {
            "action-income": "Add Income",
            "action-expense": "Add Expense",
            "action-transactions": "View Transactions",
            "action-budget": "Manage Budget",
        }
        action_name = action_names.get(button_id)
        if action_name:
            self.notify(
                f"{action_name} will be available in a future milestone.",
                title="Coming soon",
            )

    def action_navigate(self, section: str) -> None:
        """Focus the requested navigation item and report its placeholder state."""
        button_id = self.NAVIGATION[section]
        self.query_one(f"#{button_id}", Button).focus()
        self._notify_navigation(section)

    def _notify_navigation(self, section: str) -> None:
        if section == "Dashboard":
            self.notify("You are already viewing the dashboard.", title=section)
        else:
            self.notify(
                f"{section} will be available in a future milestone.",
                title="Coming soon",
            )


if __name__ == "__main__":
    ExpenseTrackerApp().run()
