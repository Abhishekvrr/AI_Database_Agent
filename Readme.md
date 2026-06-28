# 🤖 AI Database Assistant

An AI-powered conversational database assistant that enables users to interact with SQL databases using natural language. The application converts user questions into SQL queries using a Large Language Model (LLM), executes them on a database, generates interactive visualizations, explains the results in simple language, and allows exporting query results as CSV.

---

# 📌 Overview

Traditional database systems require users to write SQL queries to retrieve information, making data access difficult for non-technical users. AI Database Assistant simplifies this process by allowing users to communicate with databases using plain English.

The application automatically understands the user's request, generates optimized SQL queries, executes them on the connected database, visualizes the results, and provides AI-generated explanations—all through an intuitive chat interface.

---

# 🎯 Problem Statement

Business users and beginners often struggle with SQL syntax and understanding database structures. This project addresses that challenge by providing an intelligent conversational interface that eliminates the need to manually write SQL while making database exploration faster and more accessible.

---

# 💡 Solution

The AI Database Assistant uses a Large Language Model (LLM) to translate natural language into SQL queries. It then executes the generated SQL against a SQLite database and presents the results through tables, charts, ER diagrams, AI-generated explanations, and downloadable CSV reports.

---

# ✨ Features

### 💬 Conversational AI

* Natural Language to SQL Conversion
* Context-aware conversations
* AI-generated SQL queries

### 🗄️ Database Operations

* Database Schema Discovery
* SQL Query Execution
* SQLite Database Integration

### 📊 Data Visualization

* Automatic Chart Generation
* Bar Charts
* Line Charts
* Pie Charts
* Interactive Plotly Visualizations

### 🗂 Database Understanding

* Entity Relationship (ER) Diagram Generation
* Database Schema Viewer

### 🧠 AI Insights

* AI-generated explanations of query results
* Business insight summaries

### 📥 Export Features

* CSV Download for Query Results

---

# ⚙️ System Workflow

1. User enters a question in natural language.
2. AI analyzes the database schema.
3. SQL query is generated.
4. SQL query is executed.
5. Results are displayed in a table.
6. Charts are automatically generated.
7. AI explains the retrieved data.
8. User can download results as a CSV file.

---

# 🛠️ Technology Stack

## Frontend

* Streamlit

## Backend

* Python

## Database

* SQLite

## AI Model

* Groq API
* Llama 3.3 70B Versatile

## Libraries

* Pandas
* Plotly
* SQLite3
* python-dotenv
* Groq SDK

---

# 💬 Sample Prompts

Try asking the AI Database Assistant the following questions to explore its capabilities.

### 👥 Customer Queries

- Show all customers.
- List all customer names.
- How many customers are there?
- Show customers sorted by name.
- Display customer emails.

### 📦 Product Queries

- Show all products.
- List all product names.
- Show the top 5 expensive products.
- Show products sorted by price.
- Count the total number of products.

### 🛒 Order Queries

- Show all orders.
- Display the latest orders.
- Calculate the total revenue.
- Show the top 5 highest-value orders.
- Count the total number of orders.

### 📊 Visualization Queries

- Show product prices as a bar chart.
- Generate a pie chart for product categories.
- Display monthly sales as a line chart.
- Create a chart for order amounts.

### 🗂 Database Queries

- Draw the ER diagram.
- Show the database schema.
- Display the database structure.

### 🧠 AI Explanation

- Explain this data.
- Summarize the query results.
- Give insights from the retrieved data.

### ⚠️ Error Handling

If a requested table or data does not exist, the assistant gracefully responds with a helpful message instead of displaying database errors.

Example:

User:
> Show all employees

Assistant:

⚠️ Requested data is not available in this database.

Available Tables:
- customers
- products
- orders
- tentants


# 📸 Project Outputs

## 🏠 Home Page

Displays the conversational interface where users interact with the AI Database Assistant.


![Home Page](./OutputScreenshots/home.png.png)
---

## 💬 Natural Language Query

Example User Prompt:

> Show the top 5 products by revenue.


![Natural Language Query](./OutputScreenshots/query.png)

```

---

## ⚙️ Generated SQL

The AI converts the user's question into an optimized SQL query.

Example:

```sql
SELECT product_name, SUM(revenue) AS total_revenue
FROM orders
GROUP BY product_name
ORDER BY total_revenue DESC
LIMIT 5;
```

![Generated SQL](./OutputScreenshots/query.png)
---

## 📋 Query Results

Displays the retrieved data in an interactive table.

![Query Results](./OutputScreenshots/qurey1.png)
---

## 📊 Interactive Visualization

Automatically generates charts based on the returned data.

Supported Visualizations:

* Bar Chart
* Line Chart
* Pie Chart

![Chart](./OutputScreenshots/piechart.png)

---




---

## 📥 CSV Download

Allows users to export query results for further analysis.

![CSV Download](./OutputScreenshots/csv_download.png)

---

# 📂 Project Structure

```text
AI_Database_Agent/
│
├── app.py
├── database.py
├── gemini.py
├── charts.py
├── flowcharts.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── database/
   └── ecommerce.db

```

---

# 🚀 Installation

```bash
git clone <repository-url>

cd AI_Database_Agent

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py
```

---

# 📈 Future Enhancements

* Multi-Database Support (MySQL, PostgreSQL)
* Voice-Based Database Queries
* Query History
* Dashboard Builder
* PDF Report Generation
* User Authentication
* Cloud Database Connectivity

---

# 👨‍💻 Developer

**Abhishek Modi**
**Sana Teja Thanusha**
**Palamarthi Nagasri**


B.Tech – Computer Science Engineering - AIML

---

# ⭐ Support

If you found this project helpful, consider giving this repository a ⭐ on GitHub.
