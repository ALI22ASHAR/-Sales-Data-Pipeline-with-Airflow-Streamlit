📊 Sales Data Pipeline with Airflow & Streamlit

🚀 Project Overview
This project demonstrates a complete Data Engineering + Data Science pipeline using:

- Apache Airflow (Workflow Automation)
- Python (ETL Processing)
- SQLite (Database)
- Streamlit (Dashboard)

The system automatically:
1. Extracts raw sales data
2. Transforms it into clean structured format
3. Loads it into a database
4. Visualizes insights in a live dashboard

---

🏗️ Project Architecture

Raw Data → ETL Pipeline → Database → Dashboard

- Raw Data (Data Lake) → `data/raw/`
- Processed Data (Warehouse) → SQLite DB
- Automation → Airflow DAG
- Visualization → Streamlit Dashboard

---

⚙️ Tech Stack

- Python
- Pandas
- Apache Airflow
- SQLite
- Streamlit

---

📂 Project Structure
sales_project/
│
├── dags/
│ └── sales_dag.py
│
├── scripts/
│ └── etl.py
│
├── data/
│ └── raw/
│ └── data.csv
│
├── database/
│ └── sales.db
│
├── dashboard/
│ └── app.py
│
├── requirements.txt
└── README.md


---

🔄 How It Works

Step 1: ETL Pipeline
- Extracts raw CSV data
- Cleans & transforms data
- Loads into SQLite database

Step 2: Airflow Automation
- Runs ETL pipeline daily
- Handles scheduling and monitoring

Step 3: Dashboard
- Fetches latest data from DB
- Displays metrics and charts

---

▶️ How to Run

1. Install dependencies
```bash
pip install -r requirements.txt
