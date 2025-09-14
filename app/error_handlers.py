from flask import jsonify
from .exceptions import ApiError
from werkzeug.exceptions import NotFound

def register_error_handlers(app):
    @app.errorhandler(ApiError)
    def handle_api_error(err: ApiError):
        return jsonify(err.to_dict()), err.http_status

    @app.errorhandler(400)
    def handle_400(err):
        return jsonify({"error": {"code": "Bad Request", "message": str(err) or "Bad request."}}), 400

    @app.errorhandler(415)
    def handle_415(err):
        return jsonify({"error": {"code": "Unsupported Media Type", "message": "Use Content-Type: application/json"}}), 415

    @app.errorhandler(Exception)
    def handle_uncaught(err):
        return jsonify({"error": {"code": "Internal Error", "message": "Something went wrong. Please try again."}}), 500



    @app.errorhandler(404)
    def handle_404(err: NotFound):
        return jsonify({"error": {"code": "Not Found", "message": "Use POST /api/match-prompt"}}), 404
