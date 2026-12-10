import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)

DATA_PATH = os.environ.get("JOBS_DATA_PATH", "data/jobs.json")
JOBS = load(DATA_PATH)


@app.get("/jobs")
def get_jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_param = request.args.get("fresher_only", "true").lower()
    fresher_only = fresher_param not in ("false", "0", "no")

    matches = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify({"count": len(matches), "jobs": matches})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
