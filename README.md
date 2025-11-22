# UK Property Price Data Analytics Pipeline

A comprehensive data pipeline built with Kestra for ingesting, transforming, and visualizing UK property price data using modern data engineering tools.

## 🎯 Project Overview

This project demonstrates a complete end-to-end data pipeline for analyzing UK property market trends. The pipeline automatically ingests property transaction data from the UK government's open data portal, processes it through multiple transformation stages, and presents insights through interactive dashboards.

## Architecture

![Architecture Diagram](photos/uk_pp.drawio.png)

- **Orchestration**: Kestra for workflow management
- **Data Storage**: PostgreSQL for raw and transformed data
- **Transformations**: Python with pandas for data processing
- **Visualization**: Metabase for interactive dashboards
- **Containerization**: Docker Compose for easy deployment

## 📊 Pipeline Tasks Overview

![Flow Graph](photos/flow-graph.png)

The pipeline consists of 10 main orchestrated tasks:

1. **set_label** - Sets execution labels for workflow tracking
2. **download_data** - Downloads UK property price data from gov.uk
3. **create_table** - Creates the main database table structure
4. **create_staging_table** - Creates staging table for data processing
5. **truncate_staging_table** - Clears staging table for fresh data load
6. **load_data_to_staging** - Loads raw CSV data into staging table
7. **add_unique_id** - Generates unique identifiers for each record
8. **merge_data** - Merges staging data into main table
9. **run_transformations** - Executes Python transformations to create 5 analytical reports:
   - District and Town Sales Report
   - Yearly Transaction Summary
   - Annual Property Type Summary
   - Cumulative Sales by County
   - Sales Analysis by Weekday
10. **purge_files** - Cleans up temporary files after processing

## 🚀 Quick Start

1. **Clone the repository**:
   ```bash
   git clone https://github.com/AmmarrOsama/UK-Property-Price-Data-Pipeline.git
   cd UK-Property-Price-Data-Pipeline
   ```

2. **Start the services**:
   ```bash
   docker-compose up -d
   ```

3. **Access the services**:
   - **Kestra UI**: http://localhost:8080 (admin@localhost.dev / Kestra1234)
   - **Metabase Dashboards**: http://localhost:3000 
   - **pgAdmin**: http://localhost:8081

4. **Configure and run the pipeline**:
   - Update the `project_path` variable in `uk_pp_flow.yml` to match your project directory (currently set to `{current-directory}`)
   - Go to Kestra UI at http://localhost:8080
   - Import the flow from `uk_pp_flow.yml`
   - Execute the flow and monitor progress
   - Access Metabase dashboards once pipeline completes


## 📊 Metabase Dashboard

![UK Property Market Analytics Dashboard](photos/Metabase%20-%20UK%20Property%20Market%20Analytics%20Dashboard-1.png)


## 🛠️ Technologies Used

- **Kestra**: Workflow orchestration and scheduling
- **PostgreSQL**: Relational database for data storage
- **Python**: Data processing with pandas, SQLAlchemy, psycopg2
- **Docker**: Containerization and service orchestration
- **Metabase**: Business intelligence and data visualization

## 📝 Data Source

This project uses the UK House Price Paid Data from HM Land Registry, available under the Open Government License.

**Data Source Link**: https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads