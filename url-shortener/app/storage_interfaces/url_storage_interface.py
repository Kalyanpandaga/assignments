from abc import ABC, abstractmethod
from app.dtos.url_dto import URLDTO

class URLStorageInterface(ABC):
    @abstractmethod
    def save_url(self, dto: URLDTO): pass

    @abstractmethod
    def get_url(self, code: str) -> URLDTO | None: pass

    @abstractmethod
    def increment_clicks(self, code: str): pass
