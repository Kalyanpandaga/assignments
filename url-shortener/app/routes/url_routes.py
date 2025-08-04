from flask import Blueprint, request, redirect
from app.interactors.shorten_url_interactor import ShortenURLInteractor
from app.interactors.redirect_url_interactor import RedirectURLInteractor
from app.interactors.get_stats_interactor import GetStatsInteractor
from app.storage_implementations.in_memory_storage import InMemoryStorage
from app.presenter_implementations.url_presenter import URLPresenter
from app.dtos.url_dto import URLDTO
from app.utils.validators import validate_url

url_bp = Blueprint("url", __name__)
storage = InMemoryStorage()
presenter = URLPresenter()

@url_bp.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json(force=True)
    original_url = data.get("url")

    if not original_url or not validate_url(original_url):
        return presenter.get_invalid_url_response()

    interactor = ShortenURLInteractor(storage=storage)
    dto = interactor.shorten(original_url)
    return presenter.get_shortened_url_response(dto)


@url_bp.route("/<string:code>", methods=["GET"])
def redirect_url(code):
    interactor = RedirectURLInteractor(storage=storage)
    result = interactor.redirect(code)
    if result is None:
        return presenter.get_url_not_found_response()
    return redirect(result)


@url_bp.route("/api/stats/<string:code>", methods=["GET"])
def stats(code):
    interactor = GetStatsInteractor(storage=storage)
    dto = interactor.get_stats(code)
    if dto is None:
        return presenter.get_url_not_found_response()
    return presenter.get_stats_response(dto)