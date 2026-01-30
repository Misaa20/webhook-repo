from flask import Blueprint, jsonify, render_template
from app.extensions import mongo

events_bp = Blueprint('events', __name__)


@events_bp.route("/")
def index():
    """Render the main UI page."""
    return render_template("index.html")


@events_bp.route("/api/events", methods=["GET"])
def get_events():
    """Return all events from MongoDB for UI polling."""
    try:
        events = list(mongo.events.find({}, {"_id": 0}).sort("_id", -1))
        return jsonify(events), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
