# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-FileCopyrightText: UCLouvain
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Serial claims tests."""

from copy import deepcopy
from datetime import datetime, timedelta
from unittest import mock

from jinja2 import TemplateError

from rero_ils.modules.holdings.api import Holding
from rero_ils.modules.holdings.utils import create_next_late_expected_issues
from rero_ils.modules.items.api import Item, ItemsSearch
from rero_ils.modules.items.models import ItemIssueStatus
from rero_ils.modules.items.tasks import process_late_issues


def test_late_expected_render_error(holding_lib_martigny_w_patterns, holding_lib_sion_w_patterns):
    """Test that a render error does not stop the late issues creation."""
    for error in [TemplateError, IndexError]:
        with mock.patch.object(Holding, "_get_next_issue_display_text", side_effect=error) as render:
            assert create_next_late_expected_issues() == 0
        assert render.call_count == 2


def test_late_expected(holding_lib_martigny_w_patterns, holding_lib_sion_w_patterns, yesterday, tomorrow):
    """Test automatic change of late expected issues status to late."""
    martigny = holding_lib_martigny_w_patterns
    sion = holding_lib_sion_w_patterns

    def get_late_issues(holding):
        return Item.get_issues_by_status(ItemIssueStatus.LATE, holdings_pid=holding.pid)

    # these two holdings has no late
    assert not len(list(get_late_issues(martigny)))
    assert not len(list(get_late_issues(sion)))

    # for these holdings records, the need date is already passed
    # system will receive the issue and change its status to late
    process_late_issues(dbcommit=True, reindex=True)
    assert len(list(get_late_issues(martigny))) == 1
    assert len(list(get_late_issues(sion))) == 1

    # create a second late issue for Martigny and no more for Sion
    sion["patterns"]["next_expected_date"] = tomorrow.strftime("%Y-%m-%d")
    sion.update(sion, dbcommit=True, reindex=True)
    martigny["patterns"]["next_expected_date"] = yesterday.strftime("%Y-%m-%d")
    martigny.update(martigny, dbcommit=True, reindex=True)

    process_late_issues(dbcommit=True, reindex=True)
    assert len(list(get_late_issues(martigny))) == 2
    assert len(list(get_late_issues(sion))) == 1

    # change the acq_status of Martigny holding.
    # as Martigny holding isn't yet considered as alive, no new issue should
    # be generated. The late issue count still the same (=2)
    martigny = Holding.get_record_by_pid(martigny.pid)
    martigny_data = deepcopy(martigny)
    date2 = datetime.now() - timedelta(days=1)
    martigny["patterns"]["next_expected_date"] = date2.strftime("%Y-%m-%d")
    martigny["acquisition_status"] = "not_currently_received"
    martigny.update(martigny, dbcommit=True, reindex=True)

    process_late_issues(dbcommit=True, reindex=True)
    late_issues = list(get_late_issues(martigny))
    assert len(late_issues) == 2  # no new late issue than before

    # Get a late issues and update it's expected date : this will be set the
    # `sort_key` field
    issue = late_issues[0]
    assert issue.issue_status == ItemIssueStatus.LATE
    original_expected_date = issue.expected_date
    search_issue = ItemsSearch().get_record_by_pid(issue.pid)
    assert not issue.sort_date
    assert search_issue["issue"]["sort_key"] == original_expected_date

    issue.expected_date = tomorrow.strftime("%Y-%m-%d")
    issue = issue.update(issue, dbcommit=True, reindex=True)
    assert issue.sort_date == original_expected_date
    assert issue.issue_status == ItemIssueStatus.EXPECTED

    # Now set the issue `expected_date` to an over date and run again the task.
    # The previous issue should be updated to `LATE` status
    issue.expected_date = yesterday.strftime("%Y-%m-%d")
    issue.update(issue, dbcommit=True, reindex=True)
    ItemsSearch.flush_and_refresh()
    process_late_issues(dbcommit=True, reindex=True)

    issue = Item.get_record_by_pid(issue.pid)
    assert issue.issue_status == ItemIssueStatus.LATE

    # reset Martigny holding
    martigny.update(martigny_data, dbcommit=True, reindex=True)
