import base64
import os
import json
from flask import Flask, request
from google.cloud import logging

app = Flask(__name__)

# Instantiates a client
logging_client = logging.Client()

# The name of the log to write to
log_name = "pubsub-processor"
# Selects the log to write to
logger = logging_client.logger(log_name)

@app.route("/", methods=["POST"])
def index():
    envelope = request.get_json()
    if not envelope:
        msg = "no Pub/Sub message received"
        print(f"error: {msg}")
        return f"Bad Request: {msg}", 400

    if not isinstance(envelope, dict) or "message" not in envelope:
        msg = "invalid Pub/Sub message format"
        print(f"error: {msg}")
        return f"Bad Request: {msg}", 400

    pubsub_message = envelope["message"]

    if isinstance(pubsub_message, dict) and "data" in pubsub_message:
        try:
            data = json.loads(base64.b64decode(pubsub_message["data"]).decode())

            # Extract run_id from the notification payload
            run_id = data.get("metadata", {}).get("run_id")

            log_payload = {
                "message": "Processing file.",
                "file_name": data.get("name"),
                "bucket": data.get("bucket"),
                "metageneration": data.get("metageneration"),
                "timeCreated": data.get("timeCreated"),
                "updated": data.get("updated"),
            }
            if run_id:
                log_payload["run_id"] = run_id

            logger.log_struct(log_payload, severity="INFO")
            return "", 204
        except Exception as e:
            logger.log_struct(
                {"message": f"Error processing message: {e}"}, severity="ERROR"
            )
            return "", 500
    
    return "", 204

if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=PORT)
