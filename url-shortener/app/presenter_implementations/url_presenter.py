from flask import jsonify
from app.presenter_interfaces.url_presenter_interface import URLPresenterInterface
from app.dtos.url_dto import URLDTO

class URLPresenter(URLPresenterInterface):
    def get_shortened_url_response(self, dto: URLDTO):
        return jsonify({
            "short_code": dto.short_code,
            "short_url": f"http://localhost:5000/{dto.short_code}"
        }), 201

    def get_invalid_url_response(self):
        return jsonify({
            "status_code": 400,
            "error_code": "INVALID_URL",
            "error_message": "Provided URL is not valid"
        }), 400

    def get_url_not_found_response(self):
        return jsonify({
            "status_code": 404,
            "error_code": "NOT_FOUND",
            "error_message": "Short URL not found"
        }), 404

    def get_stats_response(self, dto: URLDTO):
        return jsonify({
            "url": dto.original_url,
            "clicks": dto.clicks,
            "created_at": dto.created_at.isoformat()
        }), 200
