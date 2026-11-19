# Personal & Small Business Expense Tracker

A Python-based expense tracking application built with **Streamlit, SQLite, and Pandas** that helps individuals and small businesses record, manage, and analyze their spending.

The application provides an interactive dashboard for tracking expenses, visualizing spending patterns, and exporting financial reports to support better financial decision-making.

## Features

### 1. Expense Management
- Add expenses with a date, category, description, and amount.
- Organize expenses into predefined spending categories.
- Store expense records in a local SQLite database.
- Delete expenses using their unique expense ID.

### 2. Expense History
- View all recorded expenses in an interactive table.
- Review transaction details, including dates, categories, descriptions, and amounts.
- Manage stored expenses through a simple user interface.

### 3. Financial Reports & Analytics
- Calculate total spending across all recorded expenses.
- Visualize spending by category using bar charts.
- Analyze monthly spending trends using line charts.
- Export expense data as CSV files for additional analysis.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and backend development |
| Streamlit | Interactive web application and user interface |
| SQLite | Relational database for expense storage |
| Pandas | Data processing, aggregation, and analysis |
| CSV | Financial data export |

## Installation & Setup

### Prerequisites

- Python 3.9 or newer
- pip (Python package manager)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/expense-tracker.git
cd expense-tracker
```

### 2. Install Dependencies

```bash
pip install streamlit pandas
```

### 3. Run the Application

```bash
streamlit run app.py
```

The application will launch in your browser, typically at:

`http://localhost:8501`

## How to Use

**Add an Expense**

1. Navigate to the "Add Expense" page.
2. Select the transaction date.
3. Choose an expense category.
4. Enter a description and amount.
5. Click "Save Expense" to store the transaction.

**View and Manage Expenses**

1. Navigate to the "View Expenses" page.
2. Review previously recorded transactions.
3. Enter an expense ID to delete a transaction.

**Generate Financial Reports**

1. Navigate to the "Reports" page.
2. Review total spending.
3. Analyze spending by category.
4. Examine monthly spending trends.
5. Download expense data as a CSV file.

## Database Structure

The application uses SQLite to maintain persistent expense records.

**Table: `expenses`**

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Unique expense identifier (Primary Key) |
| date | TEXT | Transaction date |
| category | TEXT | Expense category |
| description | TEXT | Transaction description |
| amount | REAL | Expense amount |

The database (`expenses.db`) is automatically created when the application runs for the first time.

## Project Structure

```text
expense-tracker/
│
├── app.py             # Main Streamlit application
├── requirements.txt   # Python dependencies
├── expenses.db        # SQLite database (auto-generated)
└── README.md          # Project documentation
```

**requirements.txt**

```text
streamlit
pandas
```

## Skills Demonstrated

This project demonstrates practical experience with:

- **Python Development:** Building an interactive application with database integration.
- **SQL & Database Management:** Creating database tables and performing INSERT, SELECT, and DELETE operations.
- **Data Analytics:** Using Pandas to aggregate and analyze financial transactions.
- **Data Visualization:** Presenting spending patterns through interactive charts.
- **Data Management:** Maintaining persistent records and exporting structured datasets.
- **Application Development:** Designing a user-friendly interface with multiple navigation pages.

## Future Improvements

Potential enhancements include:

- User authentication and individual accounts.
- Monthly budgets and spending alerts.
- Expense editing and advanced filtering.
- AI-powered spending insights and recommendations.
- Automated expense categorization.
- Income tracking and profit/loss reporting.
- Cloud database integration.
- Enhanced financial dashboards.

## Project Purpose

This project was developed to strengthen practical skills in Python programming, relational databases, data analysis, and interactive application development.

By combining SQL-based data storage with financial reporting and visualization, the application demonstrates how software and data analytics can support everyday financial management and small business operations.

## Author

**Kaysen Acfalle**

Gonzaga University  
B.S. Business Administration — Management Information Systems  
Minor in Computer Science

Interests: Cybersecurity, Information Technology, Data Analytics, and Business Systems.
