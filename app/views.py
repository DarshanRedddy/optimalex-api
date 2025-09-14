from flask import Blueprint, request, jsonify
from .validators import validate_payload
from .services import match_prompt
from .exceptions import BadRequestError

api_bp = Blueprint("api", __name__)

@api_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@api_bp.route("/match-prompt", methods=["POST"])
def match_prompt_view():
    if not request.is_json:
        raise BadRequestError("Request must be application/json with a valid JSON body.")
    payload = request.get_json(silent=True)
    if payload is None:
        raise BadRequestError("Malformed JSON. Please send a valid JSON body.")
    data = validate_payload(payload)
    label = match_prompt(data)
    return jsonify({"prompt": label}), 200
