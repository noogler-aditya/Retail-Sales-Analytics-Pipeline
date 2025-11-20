# 🇮🇳 Indian Retail Sales Analytics Pipeline

A comprehensive end-to-end data engineering and visualization project that processes retail sales data from Tier 2 & 3 Indian cities. This pipeline ingests raw data, processes it using PySpark, stores it in PostgreSQL, serves it via a FastAPI backend, and visualizes insights on a professional Streamlit dashboard.

![Dashboard Preview](https://via.placeholder.com/800x400?text=Retail+Sales+Dashboard+Preview)

## 🏗️ Architecture

The project follows a modern data engineering workflow:

1.  **Data Ingestion**: Generates/Ingests raw CSV data (`data_ingestion/fetch_sales.py`).
2.  **ETL Processing**: **PySpark** cleans, aggregates, and transforms the data (`processing/spark_etl.py`).
3.  **Data Storage**: Processed data is loaded into a **PostgreSQL** database (`db/load_to_db.py`).
4.  **Backend API**: **FastAPI** serves the data via REST endpoints (`api/main.py`).
5.  **Frontend Dashboard**: **Streamlit** consumes the API to display interactive charts and KPIs (`dashboard/app.py`).

## 🛠️ Tech Stack

*   **Language**: Python 3.9+
*   **ETL**: PySpark
*   **Database**: PostgreSQL
*   **Backend**: FastAPI, Uvicorn
*   **Frontend**: Streamlit, Plotly
*   **Containerization**: (Optional) Docker ready

## 🚀 Getting Started

### Prerequisites

*   Python 3.8 or higher
*   PostgreSQL installed and running locally
*   Java (for PySpark)

### 1. Clone & Setup

```bash
git clone <your-repo-url>
cd retail-pipeline-org

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirement.txt
```

### 2. Database Configuration

Ensure PostgreSQL is running. Create a `.env` file in the root directory:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sales_db
DB_USER=your_postgres_user  # e.g., postgres or aditya
DB_PASS=your_password
```

### 3. Run the Data Pipeline

Execute the following scripts in order to populate your database:

```bash
# 1. Generate/Fetch Raw Data
python data_ingestion/fetch_sales.py

# 2. Run PySpark ETL Job
python processing/spark_etl.py

# 3. Load Processed Data to PostgreSQL
python db/load_to_db.py
```

### 4. Launch the Application

You need to run the Backend and Frontend in separate terminal windows.

**Terminal 1: Start FastAPI Backend**
```bash
uvicorn api.main:app --reload
# API will be running at http://localhost:8000
```

**Terminal 2: Start Streamlit Dashboard**
```bash
streamlit run dashboard/app.py
# Dashboard will open at http://localhost:8501
```

## 📂 Project Structure

```
├── api/
│   └── main.py              # FastAPI application
├── dashboard/
│   └── app.py               # Streamlit dashboard
├── data/                    # Data storage (Raw & Processed)
├── data_ingestion/
│   └── fetch_sales.py       # Data generation script
├── db/
│   └── load_to_db.py        # Database loader script
├── processing/
│   └── spark_etl.py         # PySpark ETL job
├── .env                     # Environment variables
├── requirement.txt          # Python dependencies
└── README.md                # Project documentation
```

## 📊 Features

*   **Weighted Average Calculation**: Accurate transaction value metrics.
*   **Interactive Filtering**: Filter sales data by City.
*   **Visualizations**:
    *   KPI Cards (Revenue, Avg Transaction, Active Products).
    *   Top 10 Products Bar Chart.
    *   Sales vs. Volume Scatter Plot.
*   **Data Export**: Download filtered data as CSV.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
