"""STAC-based data access for Sentinel-1 and Sentinel-2 over tropical AOIs.

Designed for cloud-native workflows using Planetary Computer / Microsoft STAC
and local or remote COG reading via stackstac / odc-stac.
"""

from __future__ import annotations

from typing import Any, Optional

import pystac_client
import planetary_computer as pc
from pystac import ItemCollection


def get_stac_client(
    url: str = "https://planetarycomputer.microsoft.com/api/stac/v1",
    modify_with_pc: bool = True,
) -> pystac_client.Client:
    """Return a configured STAC client."""
    client = pystac_client.Client.open(url)
    if modify_with_pc:
        client = pc.sign_inplace(client)  # type: ignore
    return client


def search_sentinel1(
    bbox: list[float],
    datetime: str,
    max_items: int = 50,
    collections: list[str] | None = None,
) -> ItemCollection:
    """Search Sentinel-1 GRD (C-band) items.

    Parameters
    ----------
    bbox : [minx, miny, maxx, maxy] in EPSG:4326
    datetime : ISO8601 interval, e.g. "2023-01-01/2023-12-31"
    """
    if collections is None:
        collections = ["sentinel-1-grd"]

    client = get_stac_client()
    search = client.search(
        collections=collections,
        bbox=bbox,
        datetime=datetime,
        max_items=max_items,
    )
    return search.item_collection()


def search_sentinel2(
    bbox: list[float],
    datetime: str,
    max_items: int = 50,
    cloud_cover_lt: float = 80.0,
) -> ItemCollection:
    """Search Sentinel-2 L2A items with optional cloud filter."""
    client = get_stac_client()
    search = client.search(
        collections=["sentinel-2-l2a"],
        bbox=bbox,
        datetime=datetime,
        max_items=max_items,
        query={"eo:cloud_cover": {"lt": cloud_cover_lt}},
    )
    return search.item_collection()


# Placeholder for ALOS-2 / PALSAR (requires different catalog or commercial access)
def search_alos2_placeholder(*args: Any, **kwargs: Any) -> None:
    """ALOS-2 / PALSAR L-band access is not yet implemented.

    Options to explore:
    - JAXA ALOS-2 open data portals
    - Commercial providers
    - Existing archives already processed to analysis-ready format
    """
    raise NotImplementedError("ALOS-2 / PALSAR loader pending")
