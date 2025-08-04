import secrets
from datetime import datetime, timedelta
from app.storage_interfaces.url_storage_interface import URLStorageInterface
from app.dtos.url_dto import URLDTO

class ShortenURLInteractor:
    def __init__(self, storage: URLStorageInterface):
        self.storage = storage

    def shorten(self, original_url: str) -> URLDTO:
        for _ in range(2):  # try max twice for collision
            short_code = secrets.token_urlsafe(4)[:6]
            if not self.storage.get_url(short_code):
                break
        else:
            raise Exception("SHORT_URL_GENERATION_FAILED")

        now = datetime.utcnow()
        expires_at = now + timedelta(days=30)
        dto = URLDTO(
            original_url=original_url,
            short_code=short_code,
            created_at=now,
            clicks=0,
            expires_at=expires_at,
        )
        self.storage.save_url(dto)
        return dto