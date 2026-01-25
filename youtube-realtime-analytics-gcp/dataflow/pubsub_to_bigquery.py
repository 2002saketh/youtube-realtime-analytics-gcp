import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions
import json

PROJECT_ID = "your-gcp-project"
SUBSCRIPTION = "projects/your-gcp-project/subscriptions/youtube-analytics-sub"
BQ_TABLE = "your-gcp-project:youtube.analytics"

class ParseJson(beam.DoFn):
    def process(self, element):
        record = json.loads(element.decode("utf-8"))
        yield {
            "video_id": record["video_id"],
            "views": int(record["views"]),
            "likes": int(record["likes"]),
            "comments": int(record["comments"]),
            "fetched_at": record["fetched_at"]
        }

options = PipelineOptions(streaming=True, save_main_session=True)

with beam.Pipeline(options=options) as p:
    (
        p
        | "ReadFromPubSub" >> beam.io.ReadFromPubSub(subscription=SUBSCRIPTION)
        | "ParseJson" >> beam.ParDo(ParseJson())
        | "WriteToBigQuery" >> beam.io.WriteToBigQuery(
            BQ_TABLE,
            schema="video_id:STRING, views:INTEGER, likes:INTEGER, comments:INTEGER, fetched_at:TIMESTAMP",
            write_disposition=beam.io.BigQueryDisposition.WRITE_APPEND
        )
    )
