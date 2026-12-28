import pytest

from ecoloop.models import Observation


def test_observation_has_id_and_serializes():
    record = Observation(observed_on="2026-12-28", common_name="narra")
    data = record.to_dict()
    assert data["common_name"] == "narra"
    assert data["observation_id"]


def test_rejects_invalid_date():
    with pytest.raises(ValueError):
        Observation(observed_on="28-12-2026", common_name="narra")


def test_rejects_missing_species_name():
    with pytest.raises(ValueError):
        Observation(observed_on="2026-12-28")


def test_rejects_invalid_identification_status():
    with pytest.raises(ValueError):
        Observation(observed_on="2026-12-28", common_name="narra", identification_status="certain")
