import pytest

from geodatasets.api import CACHE


@pytest.fixture
def cache_dir(tmp_path, monkeypatch):
    """Start with an empty cache without removing any local datasets."""
    monkeypatch.setattr(CACHE, "path", tmp_path)
    return tmp_path
