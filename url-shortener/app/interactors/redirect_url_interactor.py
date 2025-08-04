from datetime import datetime
from app.storage_interfaces.url_storage_interface import URLStorageInterface

class RedirectURLInteractor:
    def __init__(self, storage: URLStorageInterface):
        self.storage = storage

    def redirect(self, code: str) -> str | None:
        dto = self.storage.get_url(code)
        if not dto:
            return None
        if dto.expires_at and dto.expires_at < datetime.utcnow():
            return None
        self.storage.increment_clicks(code)
        return dto.original_url