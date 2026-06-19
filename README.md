# 🚀 Crypto Dashboard – Real-Time Data Engineering & Analytics Project

An end-to-end **real-time crypto analytics pipeline** that fetches live cryptocurrency data from APIs, processes it using Python ETL pipelines, stores it in PostgreSQL, and visualizes insights through an interactive Power BI dashboard.

---

## 📌 Project Overview

This project demonstrates a complete **real-time data workflow for crypto markets**:

- Fetching live cryptocurrency data from APIs
- Cleaning & transforming using Python ETL pipelines
- Storing structured data in PostgreSQL
- Building interactive dashboards in Power BI
- Automating updates for near real-time market insights

It replicates a real-world **data engineering pipeline for financial/crypto analytics systems**.

---

## 🧠 Key Features

- 🔄 Real-time crypto API data ingestion
- 🧹 Python-based ETL pipeline (cleaning + transformation)
- 🗄️ PostgreSQL database integration
- 📊 Interactive Power BI dashboard for market insights
- ⏱️ Automated scheduled data refresh using Python scheduler
- 📈 Scalable architecture for live financial data processing

---

## 🛠️ Tech Stack

- **Python** (ETL pipeline, automation)
- **REST API (Crypto data source)**
- **PostgreSQL** (Data storage)
- **Power BI** (Visualization & dashboards)
- **Pandas / NumPy** (Data processing)
- **SQLAlchemy** (Database connectivity)
- **Schedule / Time** (Automation)

---

## ⚙️ Project Structure
```
Crypto-Dashboard/
│
├── main.py # ETL pipeline script
├── requirements.txt # Dependencies
├── .env # API keys & database credentials
├── dashboard.pbix # Power BI dashboard file
├── README.md # Project documentation
```

---

## 🔁 Data Pipeline

## 🚧 Pipeline Architecture (API → Python ETL → PostgreSQL → Power BI)

![Pipeline Architecture](pipeline.png)

> This section explains how data flows through the system in real time.

### 📥 Step 1: Data Ingestion
- Live crypto data is fetched from a REST API using Python (`requests`)
- Raw JSON market data is collected at regular intervals

### 🧹 Step 2: ETL Processing
- Data is cleaned using Pandas
- Missing/null values handled
- Data formatted into structured tables

### 🗄️ Step 3: Database Storage
- Processed data is stored in PostgreSQL using SQLAlchemy
- Enables efficient querying for analytics

### 📊 Step 4: Visualization
- Power BI connects directly to PostgreSQL
- Dashboards update dynamically with fresh crypto data

---

## ⏱️ Automation

- Pipeline runs at scheduled intervals using Python `schedule`
- Ensures near real-time crypto market tracking without manual intervention

---

## 🚀 Getting Started

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/crypto-dashboard.git
cd crypto-dashboard
```
### 2️⃣ Install Dependencies

Make sure you have Python installed, then install all required packages:
```bash
pip install -r requirements.txt
```
### 3️⃣ Setup Environment Variables

Create a .env file:
```bash
API_KEY=your_api_key
DB_NAME=your_db
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```
### 4️⃣ Run ETL Pipeline
```bash
python main.py
```
