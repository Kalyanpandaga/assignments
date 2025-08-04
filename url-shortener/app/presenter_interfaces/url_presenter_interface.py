from abc import ABC, abstractmethod
from app.dtos.url_dto import URLDTO

class URLPresenterInterface(ABC):
    @abstractmethod
    def get_shortened_url_response(self, dto: URLDTO): pass

    @abstractmethod
    def get_invalid_url_response(self): pass

    @abstractmethod
    def get_url_not_found_response(self): pass

    @abstractmethod
    def get_stats_response(self, dto: URLDTO): pass
