from typing import Optional

class ApiError(Exception):
    code = "Error"
    http_status = 500

    def __init__(self, message: str = "An error occurred.", *, details: Optional[dict] = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}

    def to_dict(self) -> dict:
        payload = {"error": {"code": self.code, "message": self.message}}
        if self.details:
            payload["error"]["details"] = self.details
        return payload

class MissingDataError(ApiError):
    code = "Missing Data"
    http_status = 400

class InvalidPromptError(ApiError):
    code = "Invalid Prompt"
    http_status = 422

class BadRequestError(ApiError):
    code = "Bad Request"
    http_status = 400
