from app.storage_interfaces.url_storage_interface import URLStorageInterface
from app.dtos.url_dto import URLDTO

class GetStatsInteractor:
    def __init__(self, storage: URLStorageInterface):
        self.storage = storage

    def get_stats(self, code: str) -> URLDTO | None:
        return self.storage.get_url(code)