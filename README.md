# 📦 Supply Chain & Operations Performance Analytics

<p align="center">

**An End-to-End Data Analytics Project Using Python, MySQL & Power BI**

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?logo=mysql)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Status](https://img.shields.io/badge/Project-Completed-success)

</p>

## 📌 Project Overview

Supply Chain & Operations Performance Analytics is an end-to-end data analytics project developed using the DataCo Global e-commerce dataset.

The project focuses on analysing sales performance, customer purchasing behaviour, product performance and delivery operations. It uses Python for data cleaning and exploratory data analysis, MySQL for database management and SQL analysis, and Power BI for creating interactive dashboards.

The main goal is to transform raw business data into meaningful insights that can help understand operational performance and support better business decision-making.

## 📑 Table of Contents

- [Key Highlights](#-key-highlights)
- [Project Objectives](#-project-objectives)
- [Architecture](#-project-architecture)
- [Technology Stack](#-technology-stack)
- [Project Workflow](#-project-workflow)
- [Analysis Performed](#-analysis-performed)
- [Power BI Dashboard](#-power-bi-dashboard)
- [Dataset Information](#-dataset-information)
- [Installation and Setup](#-installation-and-setup)
- [Real-World Use Cases](#-real-world-use-cases)
- [Future Enhancements](#-future-enhancements)
- [Project Structure](#-project-structure)
- [Author](#-author)

## ⭐ Key Highlights

- Analysed an e-commerce dataset containing **180,519 records**.
- Prepared a cleaned dataset with **180,519 rows and 51 columns**.
- Performed data cleaning and exploratory data analysis using Python.
- Conducted SQL-based analysis using MySQL.
- Analysed **65,752 distinct orders** and **384,079 order items**.
- Examined sales trends, customer behaviour and product performance.
- Investigated delivery performance across different shipping modes and regions.
- Developed a Power BI dashboard with five analytical pages.

## 🎯 Project Objectives

- Understand the structure and quality of the raw dataset.
- Clean and prepare data for further analysis.
- Perform exploratory data analysis using Python.
- Analyse business performance using SQL queries.
- Identify sales, customer, product and delivery trends.
- Create interactive dashboards using Power BI.
- Present meaningful insights through data visualisation.

## 🏗️ Project Architecture

The project follows a sequential data analytics architecture, where data moves through different stages before being presented as business insights.

```mermaid
flowchart TD
    A["DataCo Global Dataset"] --> B["Python - Data Cleaning"]
    B --> C["Exploratory Data Analysis"]
    C --> D["Cleaned CSV Dataset"]
    D --> E["MySQL Database"]
    E --> F["SQL Analysis"]
    D --> G["Power BI Dashboard"]
    F --> H["Business Insights"]
    G --> H
```

**Architecture Explanation:**

1. **Dataset:** Original DataCo Global dataset is used as the input.
2. **Python:** Data inspection, cleaning, preparation and exploratory analysis.
3. **Cleaned CSV:** Prepared dataset used for further analysis.
4. **MySQL:** Stores the cleaned dataset for database querying.
5. **SQL:** Performs business-focused queries and analysis.
6. **Power BI:** Presents key metrics and interactive visualisations.
7. **Business Insights:** Helps understand sales and operational performance.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| MySQL | Database management |
| SQL | Data querying and analysis |
| SQLAlchemy | Database connectivity |
| PyMySQL | MySQL connection through Python |
| Power BI | Interactive dashboards |
| Spyder / Anaconda | Python development environment |

## 🔄 Project Workflow

### 1. Data Understanding
- Loaded and examined the original dataset.
- Checked the number of rows and columns.
- Inspected column names, data types and missing values.
- Identified duplicate records and unnecessary information.

### 2. Data Cleaning Using Python
- Standardised column names.
- Checked duplicate records.
- Removed the selected unnecessary columns.
- Examined missing values and data types.
- Prepared the dataset for further analysis.
- Exported the cleaned dataset as a CSV file.

### 3. Exploratory Data Analysis (EDA)
- Performed descriptive statistical analysis.
- Analysed sales and product categories.
- Examined customer and regional performance.
- Studied monthly order trends.
- Investigated delivery status.
- Used charts and statistical techniques to identify patterns.

### 4. MySQL Database Management
- Created the project database.
- Imported the cleaned CSV dataset into MySQL.
- Verified the imported records.
- Executed SQL queries for business analysis.

### 5. Power BI Dashboard Development
- Imported the cleaned dataset into Power BI.
- Created DAX measures for important performance indicators.
- Developed interactive dashboard pages.
- Used charts, cards and visualisations to present analytical findings.

## 📊 Analysis Performed

### Python Analysis
- Data inspection and descriptive statistics.
- Missing-value and duplicate checks.
- Sales distribution analysis.
- Product category analysis.
- Customer and regional analysis.
- Monthly order trends.
- Delivery status distribution.
- Correlation and statistical analysis.

### SQL Analysis
- Total records and distinct order analysis.
- Sales by product category.
- Orders by shipping mode and region.
- Monthly order and sales trends.
- Late-delivery analysis.
- Top products by quantity.
- Top customers by sales.
- Regional delivery performance.

## 📈 Power BI Dashboard

The project contains five dashboard pages designed to analyse different areas of business performance.

| Dashboard Page | Focus Area |
|---|---|
| Executive Overview | Overall business performance and KPIs |
| Delivery Performance | Shipping modes and delivery status |
| Sales Analysis | Sales trends and regional performance |
| Customer Analysis | Customer purchasing behaviour |
| Product Analysis | Product and category performance |

The dashboard helps users explore the dataset through visual reports and key performance indicators.

## 📂 Dataset Information

**Dataset:** DataCo Global E-commerce Dataset

| Description | Value |
|---|---:|
| Original Rows | 180,519 |
| Original Columns | 53 |
| Cleaned Rows | 180,519 |
| Cleaned Columns | 51 |
| Distinct Orders | 65,752 |
| Order Items | 384,079 |

The dataset contains information related to customers, orders, products, sales, shipping and delivery operations.

## ⚙️ Installation and Setup

Follow these steps to run the project on your local system.

### Prerequisites

- Python 3.x
- MySQL Server
- MySQL Workbench
- Power BI Desktop
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

```bash
cd <YOUR_PROJECT_FOLDER>
```

### Step 2: Install Required Python Libraries

```bash
pip install pandas numpy matplotlib seaborn sqlalchemy pymysql
```

### Step 3: Prepare the Dataset

- Place the original dataset in the appropriate folder.
- Update the file paths in the Python scripts according to your system.
- Run `Datacleaning.py` to perform data preparation and analysis.

### Step 4: Configure MySQL

- Start MySQL Server.
- Update the database connection details in the import script.
- Run `dataco import.py` to import the cleaned dataset.
- Verify the imported table in MySQL Workbench.

### Step 5: Execute SQL Queries

Open `DataCo_DataAnalytics_project.sql` in MySQL Workbench and execute the queries to perform business analysis.

### Step 6: Open Power BI Dashboard

Open `dash.pbix` using Power BI Desktop to explore the interactive dashboard.

**Note:** Dataset files, database credentials and local file paths must be configured on the user's system. Database passwords should never be uploaded to GitHub.

## 🌍 Real-World Use Cases

This type of analytics solution can be useful in different business environments.

- **Retail and E-commerce:** Understand sales trends and customer purchasing patterns.
- **Supply Chain Management:** Monitor shipping performance and delivery operations.
- **Inventory Management:** Identify popular products and understand product demand.
- **Customer Analysis:** Study customer purchasing behaviour and sales contribution.
- **Business Decision-Making:** Use dashboards and analytical reports to support operational planning.

These are potential applications of the analytical approach, rather than integrations with live business systems.

## 🚀 Future Enhancements

The project can be extended with additional features in the future:

- Integrate real-time data sources.
- Develop automated data-cleaning pipelines.
- Add predictive analytics for sales forecasting.
- Explore machine learning for demand forecasting.
- Implement automated dashboard refresh.
- Develop advanced delivery-performance monitoring.
- Deploy the dashboard through an online reporting platform.

## 📁 Project Structure

The repository can be organised as follows:

```text
Supply-Chain-Analytics/
│
├── Datacleaning.py
├── dataco import.py
├── DataCo_DataAnalytics_project.sql
├── dash.pbix
├── DataCo_Cleaned.csv
├── DataCo_Complete_Project_Report.pdf
└── README.md
```

*The final folder structure may be adjusted according to the files included in the GitHub repository.*

## 👩‍💻 Author

**Umme Kulsum Yousuf**

BCA Graduate | Data Analytics

Project developed as part of academic learning in Data Analytics.

---

<p align="center">

**Thank you for visiting this project!**

</p>
