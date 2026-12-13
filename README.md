# 📊 AI-Powered Financial Statement Analyzer

A Python-based financial analysis dashboard that helps users analyze financial statements, evaluate business performance, and understand financial trends through interactive visualizations.
## 🌐 Live Demo
[Open Financial Statement Analyzer](https://trisha-financial-analyzer.streamlit.app)
## 🚀 Project Overview

The Financial Statement Analyzer is designed to simplify financial data analysis. Users can upload financial datasets in CSV or Excel format and automatically calculate important financial metrics.

The application presents financial insights through an interactive dashboard, making it easier to understand revenue, expenses, profitability, and business performance.

## ✨ Features

- **Financial Data Upload:** Upload financial statements in CSV and Excel formats.
- **Financial Overview:** Calculate total revenue, total expenses, and net profit.
- **Profitability Analysis:** Calculate gross profit margin, operating profit margin, and net profit margin.
- **Revenue Growth Analysis:** Track month-over-month revenue growth.
- **Expense Breakdown:** Visualize different expense categories.
- **Interactive Charts:** Explore financial performance through interactive graphs.
- **Best Performing Month:** Identify the month with the highest net profit.
- **Downloadable Reports:** Export analyzed financial data as a CSV report.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- OpenPyXL
- Git and GitHub

## 📈 Financial Metrics

| Metric | Purpose |
|---|---|
| Gross Profit | Revenue minus Cost of Goods Sold |
| Operating Profit | Gross Profit minus Operating Expenses |
| Net Profit | Operating Profit minus Interest and Tax |
| Gross Profit Margin | Measures gross profitability |
| Operating Profit Margin | Measures operating profitability |
| Net Profit Margin | Measures net profitability |
| Revenue Growth | Measures month-over-month revenue change |
| Expense Ratio | Measures expenses as a percentage of revenue |

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/trishha25/financial-statement-analyzer.git
```

### 2. Navigate to the project folder

```bash
cd financial-statement-analyzer
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

## 📂 Project Structure

```text
financial-statement-analyzer/
│
├── app.py
├── financial_analyzer.py
├── requirements.txt
├── README.md
│
├── data/
│   └── financial_data.csv
│
└── .gitignore
```

## 📊 Sample Dataset

The project includes a sample financial dataset containing monthly revenue, cost of goods sold, operating expenses, interest expenses, and tax expenses.

The sample data is synthetic and is intended for demonstration and learning purposes only.

## 🎯 Project Objective

The objective of this project is to combine programming, financial analysis, and data visualization to develop a practical tool for understanding business performance and supporting data-driven decision-making.

## 👩‍💻 Author

**Trisha War