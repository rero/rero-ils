# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-FileCopyrightText: UCLouvain
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Test library calendar changes effects on related loans."""

from invenio_accounts.testutils import login_user_via_session
from invenio_cache import current_cache

from rero_ils.modules.loans.api import Loan, LoansSearch
from tests.utils import postdata


def test_library_calendar_changes(
    client,
    librarian_martigny,
    lib_martigny,
    lib_martigny_data,
    patron_martigny,
    loc_public_martigny,
    item_lib_martigny,
    circulation_policies,
):
    """Test changes on library calendar and loan implication."""

    def get_cache(library_pid):
        cache_content = current_cache.get("library-calendar-changes") or {}
        return cache_content.get(library_pid, {})

    login_user_via_session(client, librarian_martigny.user)
    library = lib_martigny

    # INITIALIZATION :: Create a loan
    circ_params = {
        "item_pid": item_lib_martigny.pid,
        "patron_pid": patron_martigny.pid,
        "pickup_location_pid": loc_public_martigny.pid,
        "transaction_library_pid": library.pid,
        "transaction_user_pid": librarian_martigny.pid,
    }
    res, data = postdata(client, "api_item.checkout", circ_params)
    assert res.status_code == 200
    loan_pid = res.json["action_applied"]["checkout"]["pid"]
    loan = Loan.get_record_by_pid(loan_pid)
    LoansSearch.flush_and_refresh()

    # TEST#1 :: Changes on an untracked field.
    #   Related loan shouldn't be updated
    initial_enddate = loan.end_date
    library["code"] = "new code"
    library = library.update(library, dbcommit=True, reindex=False)
    loan = Loan.get_record_by_pid(loan_pid)
    assert loan.end_date == initial_enddate

    # TEST#2 :: A calendar change that leaves the due day open keeps the due date.
    #   Pin the due date to a known Wednesday, clear of the fixture's exception dates.
    due_date = "2030-03-13T23:59:00+01:00"
    loan["end_date"] = due_date
    loan.update(loan, dbcommit=True, reindex=True)
    library["exception_dates"].append({"is_open": False, "title": "unrelated closing", "start_date": "2030-04-10"})
    library = library.update(library, dbcommit=True, reindex=False)
    assert Loan.get_record_by_pid(loan_pid).end_date == due_date

    # TEST#3 :: Closing the due day moves the due date to the next open day.
    library["exception_dates"].append({"is_open": False, "title": "due day closing", "start_date": "2030-03-13"})
    library = library.update(library, dbcommit=True, reindex=False)
    assert Loan.get_record_by_pid(loan_pid).end_date == "2030-03-14T23:59:00+01:00"

    # RESET FIXTURES
    circ_params = {
        "item_pid": item_lib_martigny.pid,
        "transaction_location_pid": loc_public_martigny.pid,
        "transaction_user_pid": librarian_martigny.pid,
    }
    res, _ = postdata(client, "api_item.checkin", circ_params)
    assert res.status_code == 200
    library.update(lib_martigny_data, dbcommit=True, reindex=True)


def test_library_calendar_changes_checkout_library(
    librarian_martigny,
    librarian_saxon,
    lib_martigny,
    lib_martigny_data,
    lib_saxon,
    lib_saxon_data,
    patron_martigny,
    loc_public_martigny,
    loc_public_saxon,
    item_lib_martigny,
    circulation_policies,
):
    """Test that calendar changes follow the checkout library of the loans."""
    # An item of lib_martigny is checked out in lib_saxon, with its due date pinned
    # to a known Wednesday, clear of the fixtures' exception dates.
    _, actions = item_lib_martigny.checkout(
        patron_pid=patron_martigny.pid,
        transaction_location_pid=loc_public_saxon.pid,
        transaction_user_pid=librarian_saxon.pid,
    )
    loan = Loan.get_record_by_pid(actions["checkout"]["pid"])
    due_date = "2030-03-13T23:59:00+01:00"
    loan["end_date"] = due_date
    loan.update(loan, dbcommit=True, reindex=True)
    LoansSearch.flush_and_refresh()
    closing = {"is_open": False, "title": "due day closing", "start_date": "2030-03-13"}

    # Closing the due day in the library owning the item keeps the due date.
    lib_martigny["exception_dates"].append(closing)
    lib_martigny.update(lib_martigny, dbcommit=True, reindex=False)
    assert Loan.get_record_by_pid(loan.pid).end_date == due_date

    # Closing the due day in the checkout library moves the due date to its next open day.
    lib_saxon["exception_dates"].append(closing)
    lib_saxon.update(lib_saxon, dbcommit=True, reindex=False)
    assert Loan.get_record_by_pid(loan.pid).end_date == "2030-03-14T23:59:00+01:00"

    # RESET FIXTURES
    item_lib_martigny.checkin(
        patron_pid=patron_martigny.pid,
        transaction_location_pid=loc_public_martigny.pid,
        transaction_user_pid=librarian_martigny.pid,
    )
    lib_martigny.update(lib_martigny_data, dbcommit=True, reindex=True)
    lib_saxon.update(lib_saxon_data, dbcommit=True, reindex=True)
