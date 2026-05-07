import requests
import time

def execute_tool(tool, input_data, db=None):
    start_time = time.time()

    try:
        if tool.method == "POST":
            response = requests.post(tool.endpoint_url, json=input_data)
        else:
            response = requests.get(tool.endpoint_url, params=input_data)

        end_time = time.time()

        latency = int((end_time - start_time) * 1000)

        if db:
            tool.usage_count += 1
            tool.latency_ms = latency
            db.commit()

        is_json = "application/json" in response.headers.get("content-type", "")

        return {
            "status": "success",
            "response": response.json() if is_json else response.text,
            "latency_ms": latency
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
