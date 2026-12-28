"""Small, validated data models for community ecology records."""

from dataclasses import asdict, dataclass
from datetime import date
from typing import Literal
from uuid import uuid4

IdentificationStatus = Literal["unknown", "tentative", "verified"]


@dataclass
class Observation:
    """A reported observation; it is not automatically a scientific confirmation."""

    observed_on: str
    taxon_name: str = ""
    common_name: str = ""
    scientific_name: str = ""
    identification_status: IdentificationStatus = "unknown"
    general_location: str = ""
    notes: str = ""
    observation_id: str = ""

    def __post_init__(self) -> None:
        try:
            date.fromisoformat(self.observed_on)
        except ValueError as exc:
            raise ValueError("observed_on must use YYYY-MM-DD format") from exc
        if self.identification_status not in {"unknown", "tentative", "verified"}:
            raise ValueError("identification_status must be unknown, tentative, or verified")
        if not any((self.taxon_name.strip(), self.common_name.strip(), self.scientific_name.strip())):
            raise ValueError("provide a taxon name, common name, or scientific name")
        if not self.observation_id:
            self.observation_id = str(uuid4())

    def to_dict(self) -> dict:
        """Return a JSON-serializable representation."""
        return asdict(self)
