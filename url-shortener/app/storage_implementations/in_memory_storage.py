from app.storage_interfaces.url_storage_interface import URLStorageInterface
from app.dtos.url_dto import URLDTO

class InMemoryStorage(URLStorageInterface):
    def __init__(self):
        self.db = {}  # short_code -> URLDTO

    def save_url(self, dto: URLDTO):
        self.db[dto.short_code] = dto

    def get_url(self, code: str) -> URLDTO | None:
        return self.db.get(code)

    def increment_clicks(self, code: str):
        if code in self.db:
            self.db[code].clicks += 1
