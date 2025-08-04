from dataclasses import dataclass
from datetime import datetime

@dataclass
class URLDTO:
    original_url: str
    short_code: str
    created_at: datetime
    clicks: int
    expires_at: datetime | None