import os
import uuid
from datetime import datetime
from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI") or "mongodb+srv://eratrivedi2002_db_user:Era2003@webhook.ow5xktj.mongodb.net/?appName=webhook"
DB_NAME = os.getenv("DB_NAME") or "github_webhooks"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
events_collection = db["events"]


def format_timestamp(dt):
    """Format datetime to '1st April 2021 - 9:30 PM UTC' format."""
    day = dt.day
    if 4 <= day <= 20 or 24 <= day <= 30:
        suffix = "th"
    else:
        suffix = ["st", "nd", "rd"][day % 10 - 1]
    
    return dt.strftime(f"{day}{suffix} %B %Y - %I:%M %p UTC")


def parse_github_event(headers, payload):
    """Parse GitHub webhook payload and return event data matching schema."""
    event_type = headers.get("X-GitHub-Event", "")
    
    event_data = {
        "request_id": str(uuid.uuid4()),
        "author": "",
        "action": "",
        "from_branch": "",
        "to_branch": "",
        "timestamp": format_timestamp(datetime.utcnow())
    }
    
    if event_type == "push":
        # Push event
        event_data["action"] = "PUSH"
        event_data["author"] = payload.get("pusher", {}).get("name", "Unknown")
        ref = payload.get("ref", "")
        event_data["to_branch"] = ref.replace("refs/heads/", "") if ref else ""
        event_data["from_branch"] = ""
        
    elif event_type == "pull_request":
        pr = payload.get("pull_request", {})
        pr_action = payload.get("action", "")
        merged = pr.get("merged", False)
        
        if pr_action == "closed" and merged:
            # Merge event
            event_data["action"] = "MERGE"
            event_data["author"] = payload.get("sender", {}).get("login", "Unknown")
            event_data["from_branch"] = pr.get("head", {}).get("ref", "")
            event_data["to_branch"] = pr.get("base", {}).get("ref", "")
        elif pr_action in ["opened", "reopened", "synchronize"]:
            # Pull request event
            event_data["action"] = "PULL_REQUEST"
            event_data["author"] = payload.get("sender", {}).get("login", "Unknown")
            event_data["from_branch"] = pr.get("head", {}).get("ref", "")
            event_data["to_branch"] = pr.get("base", {}).get("ref", "")
        else:
            return None
    else:
        return None
    
    return event_data


@app.route("/")
def index():
    """Render the main UI page."""
    return render_template("index.html")


@app.route("/webhook", methods=["POST"])
def webhook():
    """Handle incoming GitHub webhook events."""
    try:
        payload = request.get_json()
        
        if not payload:
            return jsonify({"error": "No payload received"}), 400
        
        event_data = parse_github_event(request.headers, payload)
        
        if event_data:
            events_collection.insert_one(event_data)
            return jsonify({"status": "success", "request_id": event_data["request_id"]}), 200
        else:
            return jsonify({"status": "ignored", "message": "Event type not tracked"}), 200
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/events", methods=["GET"])
def get_events():
    """Return all events from MongoDB for UI polling."""
    try:
        events = list(events_collection.find({}, {"_id": 0}).sort("_id", -1))
        return jsonify(events), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
