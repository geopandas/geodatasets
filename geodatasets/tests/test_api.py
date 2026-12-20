from pathlib import Path

import pytest

import geodatasets


def test_get_url():
    url = geodatasets.get_url("nybb")
    assert (
        url
        == "https://github.com/geopandas/geodatasets/raw/refs/heads/main/data_backup/nybb_16a.zip"  # noqa
    )


@pytest.mark.request
def test_get_path(cache_dir):
    path = Path(geodatasets.get_path("nybb"))
    assert cache_dir in path.parents
    assert path.is_file()


@pytest.mark.request
def test_fetch(cache_dir):
    geodatasets.fetch("nybb")
    assert (cache_dir / "nybb_16a.zip").is_file()

    geodatasets.fetch(["geoda airbnb", "geoda atlanta"])
    assert (cache_dir / "airbnb.zip").is_file()
    assert (cache_dir / "atlanta_hom.zip").is_file()
