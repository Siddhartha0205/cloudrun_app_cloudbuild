from google.cloud import bigquery
from flask import Flask
from flask import request
import os 

app = Flask(__name__)

client = bigquery.Client()

@app.route('/')
def main(big_query_client=client):
    table_id = "coursera-course-project-487410.test_schema.us_states"
    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
    )
    uri = "C:\\Users\\20255395\\My_Training\\GCP_deployments\\End_to_End_MLOPS\\Real-world-End-to-End-Machine-Learning-Ops-on-Google-Cloud-main\\Section3-CloudBuild-CICD\\cloudrun-app-cloudbuild\\us-states.csv"
    load_job = big_query_client.load_table_from_uri(
        uri, table_id, job_config=job_config
    )

    load_job.result()  

    destination_table = big_query_client.get_table(table_id)
    return {"data": destination_table.num_rows}

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5052)))
