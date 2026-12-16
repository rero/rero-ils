# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-FileCopyrightText: UCLouvain
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Notification Record tests."""

from datetime import UTC, datetime, timedelta
from unittest import mock

import pytest
from freezegun import freeze_time
from jsonschema.exceptions import ValidationError

from rero_ils.modules.items.api import Item
from rero_ils.modules.loans.models import LoanState
from rero_ils.modules.notifications.api import Notification
from rero_ils.modules.notifications.dispatcher import Dispatcher
from rero_ils.modules.notifications.models import NotificationType
from rero_ils.modules.notifications.subclasses.at_desk import (
    AtDeskCirculationNotification,
)
from rero_ils.modules.notifications.subclasses.availability import (
    AvailabilityCirculationNotification,
)
from rero_ils.modules.notifications.subclasses.circulation import (
    CirculationNotification,
)
from rero_ils.modules.notifications.subclasses.claim_issue import (
    ClaimSerialIssueNotification,
)
from rero_ils.modules.notifications.utils import get_notification
from rero_ils.modules.patrons.dumpers import PatronNotificationDumper
from rero_ils.modules.utils import get_ref_for_pid


def test_notification_organisation_pid(app, org_martigny, notification_availability_martigny):
    """Test organisation pid has been added during the indexing."""
    assert notification_availability_martigny.organisation_pid == org_martigny.pid

    # test notification can_delete
    can, reasons = notification_availability_martigny.can_delete
    assert can
    assert reasons == {}


def test_notification_mail(notification_late_martigny, lib_martigny, mailbox):
    """Test notification creation.

    Patron communication channel is mail.
    """
    mailbox.clear()
    Dispatcher.dispatch_notifications(notification_late_martigny["pid"])
    recipient = lib_martigny.get_email(notification_late_martigny["notification_type"])
    assert recipient
    assert mailbox[0].recipients == [recipient]


def test_notification_email(notification_late_sion, patron_sion, mailbox):
    """Test overdue notification.

    Patron communication channel is email.
    """
    mailbox.clear()
    Dispatcher.dispatch_notifications(notification_late_sion["pid"])
    assert mailbox[0].recipients == [patron_sion.dumps()["email"]]


def test_notification_email_availability(notification_availability_sion, lib_sion, patron_sion, mailbox):
    """Test availability notification.

    Patron communication channel is email.
    """
    # test availability context fields
    context = AvailabilityCirculationNotification.get_notification_context(
        notifications=[notification_availability_sion]
    )
    for key in ["library", "loans", "patron"]:
        assert key in context
    assert "delay" not in context

    loan_ctx = context["loans"][0]
    for key in ["document", "pickup_name", "pickup_until"]:
        assert key in loan_ctx
    for key in [
        "barcode",
        "call_numbers",
        "library_name",
        "location_name",
        "title_text",
    ]:
        assert key in loan_ctx["document"]
    for key in ["address", "barcode", "first_name", "last_name"]:
        assert key in context["patron"]

    # The Sion library sends availability notifications 5 minutes later: the
    # notification is kept unprocessed and isn't checked for cancellation.
    mailbox.clear()
    with mock.patch.object(AvailabilityCirculationNotification, "can_be_cancelled") as can_be_cancelled:
        Dispatcher.dispatch_notifications([notification_availability_sion.pid])
        can_be_cancelled.assert_not_called()
    assert not mailbox
    notification = Notification.get_record(notification_availability_sion.id)
    assert "process_date" not in notification

    # Without pickup location (deleted after a request cancellation), the
    # notification is due so that the cancellation check can run.
    with mock.patch.object(AvailabilityCirculationNotification, "pickup_location", None):
        assert notification.is_due()
    assert not notification.is_due()

    with freeze_time(datetime.now(UTC) + timedelta(minutes=6)):
        Dispatcher.dispatch_notifications([notification_availability_sion.pid])
    assert mailbox[0].recipients == [patron_sion.dumps()["email"]]


def test_notification_at_desk_uses_its_loan(loan_validated_sion, loc_public_sion, patron_sion):
    """Test AT_DESK notification relies on its loan, not on the loans index."""
    notification = get_notification(loan_validated_sion, NotificationType.AT_DESK)

    # An outdated loans index doesn't find the request on the item yet.
    with mock.patch.object(Item, "get_first_loan_by_state", return_value=None):
        assert notification.can_be_cancelled() == (False, None)
        context = AtDeskCirculationNotification.get_notification_context(notifications=[notification])
    assert "delay" not in context
    loan_ctx = context["loans"][0]
    assert loan_ctx["pickup_name"] == loc_public_sion.get("pickup_name", loc_public_sion.get("name"))
    assert loan_ctx["patron"] == patron_sion.dumps(dumper=PatronNotificationDumper())

    # The notification is cancelled once its loan isn't AT_DESK anymore.
    notification.loan["state"] = LoanState.ITEM_ON_LOAN
    can_cancel, _ = notification.can_be_cancelled()
    assert can_cancel


def test_notification_email_aggregated(
    notification_availability_martigny,
    notification2_availability_martigny,
    lib_martigny,
    patron_martigny,
    mailbox,
):
    """Test availability notification.

    Patron communication channel is email.
    """
    mailbox.clear()
    Dispatcher.dispatch_notifications(
        [
            notification_availability_martigny["pid"],
            notification2_availability_martigny["pid"],
        ],
        verbose=True,
    )
    assert len(mailbox) == 1

    recipient = "???"
    for notification_setting in lib_martigny.get("notification_settings"):
        if notification_setting["type"] == NotificationType.AVAILABILITY:
            recipient = notification_setting["email"]
    assert mailbox[0].recipients == [recipient]


def test_notification_properties(client, holding_lib_martigny_w_patterns):
    """Test notification properties."""
    record = CirculationNotification({})
    record.__class__ = CirculationNotification
    assert record.get_recipients("cc") == []


def test_notification_extended_validation(client, item_lib_martigny):
    """Test notification extended validation process."""
    item = item_lib_martigny

    data = {"notification_type": NotificationType.AT_DESK}
    record = ClaimSerialIssueNotification(data)
    record.__class__ = ClaimSerialIssueNotification

    with pytest.raises(ValidationError) as err:
        record.validate()
    assert "isn't an ClaimSerialIssueNotification" in str(err)

    record["notification_type"] = NotificationType.CLAIM_ISSUE
    record["context"] = {"item": {"$ref": get_ref_for_pid("item", "dummy")}}
    with pytest.raises(ValidationError) as err:
        record.validate()
    assert "`item` field must be specified into `context`" in str(err)
    assert record.item_pid == "dummy"
    assert not record.get_notification_context()

    record["context"] = {"item": {"$ref": get_ref_for_pid("item", item.pid)}}
    with pytest.raises(ValidationError) as err:
        record.validate()
    assert "`item` field must reference an serial issue" in str(err)

    record["context"]["recipients"] = [{"type": "to", "address": "cc@mail.co"}]
    with (
        mock.patch.object(Item, "is_issue", True),
        pytest.raises(ValidationError) as err,
    ):
        record.validate()
    assert "Recipient type `to` and `reply_to` are required" in str(err)
