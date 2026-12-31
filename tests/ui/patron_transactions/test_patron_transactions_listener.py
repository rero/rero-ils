# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Patron transaction indexing tests."""

from unittest.mock import Mock

import pytest

from rero_ils.modules.patron_transactions.api import PatronTransaction, PatronTransactionsSearch
from rero_ils.modules.patron_transactions.listener import enrich_patron_transaction_data


@pytest.mark.parametrize(
    ("patron", "expected"),
    [
        (None, {"pid": "1"}),
        (Mock(patron={}), {"pid": "1"}),
        (Mock(patron={"barcode": []}), {"pid": "1"}),
        (Mock(patron={"barcode": ["first", "second"]}), {"pid": "1", "barcode": "first"}),
    ],
)
@pytest.mark.parametrize("loan", [None, Mock(item_pid="2")])
def test_index_closed_transaction(patron, expected, loan):
    """Keep loan details even when the patron has been deleted."""
    record = Mock(spec=PatronTransaction, patron=patron, loan=loan, document_pid="3")
    data = {"status": "closed", "patron": {"pid": "1"}}

    enrich_patron_transaction_data(None, json=data, record=record, index=PatronTransactionsSearch.Meta.index)

    expected_data = {"status": "closed", "patron": expected}
    if loan:
        expected_data["document"] = {"pid": "3", "type": "doc"}
        expected_data["item"] = {"pid": "2", "type": "item"}
    assert data == expected_data
