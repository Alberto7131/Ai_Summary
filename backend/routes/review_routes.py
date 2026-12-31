from flask import Blueprint, request, jsonify

from ai_service import summarize_text
from doc_service import validate_text

review_routes = Blueprint("review_routes", __name__)

@review_routes.route("/review", methods=["POST"])
def review_document():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")

    validate_text(text)
    result = summarize_text(text)

    return jsonify(result)
