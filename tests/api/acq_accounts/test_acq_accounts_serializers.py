# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-FileCopyrightText: UCLouvain
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Tests Serializers."""

from flask import url_for
from invenio_accounts.testutils import login_user_via_session

from rero_ils.modules.utils import get_ref_for_pid
from tests.api.acquisition.acq_utils import _del_resource, _make_resource
from tests.utils import get_csv, parse_csv, parse_xlsx


def test_csv_serializer(
    client,
    csv_header,
    librarian_martigny,
    acq_account_fiction_martigny,
    vendor_martigny,
    acq_order_fiction_martigny,
    acq_order_line_fiction_martigny,
    acq_order_line2_fiction_martigny,
    acq_receipt_fiction_martigny,
    acq_receipt_line_1_fiction_martigny,
    acq_receipt_line_2_fiction_martigny,
):
    """Test CSV formatter."""
    login_user_via_session(client, librarian_martigny.user)
    list_url = url_for("api_exports.acq_account_export", q=f"pid:{acq_account_fiction_martigny.pid}")
    response = client.get(list_url, headers=csv_header)
    assert response.status_code == 200
    data = get_csv(response)
    assert data
    assert (
        '"account_pid","account_name","account_number",'
        '"account_allocated_amount","account_available_amount",'
        '"account_current_encumbrance","account_current_expenditure",'
        '"account_available_balance"' in data
    )

    xlsx_url = url_for(
        "api_exports.acq_account_export",
        q=f"pid:{acq_account_fiction_martigny.pid}",
        format="xlsx",
    )
    xlsx_response = client.get(xlsx_url)
    assert xlsx_response.status_code == 200
    assert xlsx_response.mimetype == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    assert xlsx_response.headers["Content-Disposition"].endswith('.xlsx"')
    assert parse_xlsx(xlsx_response.get_data()) == list(parse_csv(data))


def test_csv_available_amount(client, csv_header, librarian_martigny, lib_martigny, budget_2020_martigny):
    """The available amount of the CSV export is rounded to the cent (100 - 84.13 == 15.870000000000005)."""
    login_user_via_session(client, librarian_martigny.user)
    basic_data = {
        "budget": {"$ref": get_ref_for_pid("budg", budget_2020_martigny.pid)},
        "library": {"$ref": get_ref_for_pid("lib", lib_martigny.pid)},
    }
    parent = _make_resource(client, "acac", {**basic_data, "name": "P", "allocated_amount": 100})
    child = _make_resource(
        client,
        "acac",
        {**basic_data, "name": "A", "allocated_amount": 84.13, "parent": {"$ref": get_ref_for_pid("acac", parent.pid)}},
    )

    response = client.get(url_for("api_exports.acq_account_export", q=f"pid:{parent.pid}"), headers=csv_header)
    header, row = parse_csv(get_csv(response))
    assert dict(zip(header, row))["account_available_amount"] == "15.87"

    _del_resource(client, "acac", child.pid)
    _del_resource(client, "acac", parent.pid)
