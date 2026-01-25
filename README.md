<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/b06dbf95-f52a-42ae-9b23-e54a2b298eee" />
# Real-Time YouTube Analytics Data Pipeline (GCP)

## Architecture
YouTube API → Pub/Sub → Dataflow → BigQuery → Looker Studio  
Orchestrated using Airflow (Cloud Composer)

## Tech Stack
Pub/Sub, Dataflow (Apache Beam), BigQuery, Airflow, Looker Studio

## Features
- Real-time ingestion of YouTube metrics
- Streaming pipeline
- Data validation and monitoring
- Automated orchestration
- Live dashboards

## Folder Structure
producer/ → API ingestion  
dataflow/ → streaming pipeline  
dags/ → Airflow orchestration  
sql/ → BigQuery schema

## How to Run
1. Create Pub/Sub topic & subscription  
2. Create BigQuery table  
3. Run Dataflow pipeline  
4. Trigger DAG  
5. View Looker dashboard
