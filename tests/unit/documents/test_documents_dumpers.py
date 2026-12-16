# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Document dumpers unit tests."""

import pytest

from rero_ils.modules.documents.dumpers.indexer import IndexerDumper


@pytest.mark.parametrize(
    ("item_locations", "expected"),
    [
        pytest.param([], (False, False), id="no-item"),
        pytest.param([("physical", None)], (False, True), id="physical-location"),
        pytest.param([("online", None)], (True, False), id="online-location"),
        pytest.param([("physical", "online")], (True, False), id="online-temporary-location"),
        pytest.param([("online", "physical")], (True, False), id="online-location-physical-temporary"),
        pytest.param([("physical", None), ("physical", "online")], (True, True), id="mixed-items"),
    ],
)
def test_resource_flags(item_locations, expected):
    """Classify items by their location and temporary location."""
    assert IndexerDumper._resource_flags(item_locations, {"online"}) == expected
