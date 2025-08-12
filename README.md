# Cloud Storage Trigger Performance Test

This project contains a Jupyter Notebook to test the performance of Google Cloud Storage triggers that invoke a Cloud Run service via a Pub/Sub queue.

The notebook will:

1. Set up the required Google Cloud infrastructure (Cloud Storage, Pub/Sub, Cloud Run).
2. Run a performance test by uploading files to the storage bucket.
3. Measure the end-to-end latency from file upload to Cloud Run service execution.
4. Visualize the results.
5. Provide instructions for cleaning up the created resources.

## Prerequisites

* Google Cloud SDK (`gcloud`)
* Python 3
* Jupyter Notebook or JupyterLab
* Docker

## Usage

1. **(Recommended)** Create and activate a Python virtual environment:

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2. Install the required Python packages:

    ```bash
    pip install -r requirements.txt
    ```

3. Make sure you are authenticated with Google Cloud:

    ```bash
    gcloud auth login
    gcloud auth application-default login
    ```

4. Open and run the `performance_test.ipynb` notebook.

### Example Output

![Example Output](example.png)
