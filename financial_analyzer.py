
import pandas as pd


class FinancialAnalyzer:

    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    # Load CSV or Excel file
    def load_data(self):

        file_name = getattr(
            self.file_path, "name", str(self.file_path)
        ).lower()

        if file_name.endswith(".csv"):
            self.data = pd.read_csv(self.file_path)

        elif file_name.endswith((".xlsx", ".xls")):
            self.data = pd.read_excel(self.file_path)

        else:
            raise ValueError("Unsupported file format.")

        return self.data

    # Calculate financial metrics
    def calculate_metrics(self):

        if self.data is None or self.data.empty:
            raise ValueError("The uploaded dataset is empty.")

        required_columns = [
            "Month",
            "Revenue",
            "Cost_of_Goods_Sold",
            "Operating_Expenses",
            "Interest_Expense",
            "Tax_Expense"
        ]

        missing = [
            col for col in required_columns
            if col not in self.data.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required columns: {missing}"
            )

        numeric_columns = [
            "Revenue",
            "Cost_of_Goods_Sold",
            "Operating_Expenses",
            "Interest_Expense",
            "Tax_Expense"
        ]

        for col in numeric_columns:
            self.data[col] = pd.to_numeric(
                self.data[col], errors="coerce"
            )

        if self.data[numeric_columns].isnull().any().any():
            raise ValueError(
                "Financial columns contain missing or invalid values."
            )

        if (self.data["Revenue"] <= 0).any():
            raise ValueError(
                "Revenue must be greater than zero."
            )

        # Profit calculations
        self.data["Gross_Profit"] = (
            self.data["Revenue"]
            - self.data["Cost_of_Goods_Sold"]
        )

        self.data["Operating_Profit"] = (
            self.data["Gross_Profit"]
            - self.data["Operating_Expenses"]
        )

        self.data["Net_Profit"] = (
            self.data["Operating_Profit"]
            - self.data["Interest_Expense"]
            - self.data["Tax_Expense"]
        )

        # Profitability margins
        self.data["Gross_Profit_Margin"] = (
            self.data["Gross_Profit"]
            / self.data["Revenue"]
        ) * 100

        self.data["Operating_Profit_Margin"] = (
            self.data["Operating_Profit"]
            / self.data["Revenue"]
        ) * 100

        self.data["Profit_Margin"] = (
            self.data["Net_Profit"]
            / self.data["Revenue"]
        ) * 100

        # Expense ratio
        self.data["Expense_Ratio"] = (
            (
                self.data["Cost_of_Goods_Sold"]
                + self.data["Operating_Expenses"]
                + self.data["Interest_Expense"]
                + self.data["Tax_Expense"]
            )
            / self.data["Revenue"]
        ) * 100

        # Month-over-month revenue growth
        self.data["Revenue_Growth"] = (
            self.data["Revenue"].pct_change() * 100
        )

        return self.data

    # Overall financial summary
    def get_summary(self):

        if self.data is None:
            raise ValueError(
                "Calculate financial metrics first."
            )

        total_revenue = self.data["Revenue"].sum()
        total_net_profit = self.data["Net_Profit"].sum()

        summary = {
            "Total Revenue": total_revenue,

            "Total Expenses": (
                self.data["Cost_of_Goods_Sold"].sum()
                + self.data["Operating_Expenses"].sum()
                + self.data["Interest_Expense"].sum()
                + self.data["Tax_Expense"].sum()
            ),

            "Total Net Profit": total_net_profit,

            "Average Profit Margin": (
                self.data["Profit_Margin"].mean()
            ),

            "Overall Net Profit Margin": (
                total_net_profit / total_revenue
            ) * 100
        }

        return summary

    # Best performing month
    def best_performing_month(self):

        if self.data is None:
            raise ValueError(
                "Calculate financial metrics first."
            )

        best_month = self.data.loc[
            self.data["Net_Profit"].idxmax()
        ]

        return (
            best_month["Month"],
            best_month["Net_Profit"]
        )
