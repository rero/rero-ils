# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-FileCopyrightText: UCLouvain
# SPDX-License-Identifier: AGPL-3.0-or-later

"""API for manipulating "at_desk" circulation notifications."""

from rero_ils.filter import format_date_filter
from rero_ils.modules.documents.dumpers import document_title_dumper
from rero_ils.modules.items.dumpers import ItemNotificationDumper
from rero_ils.modules.locations.api import Location
from rero_ils.modules.patrons.api import Patron
from rero_ils.modules.patrons.dumpers import PatronNotificationDumper
from rero_ils.utils import language_iso639_2to1

from .internal import InternalCirculationNotification


class AtDeskCirculationNotification(InternalCirculationNotification):
    """At_desk circulation notifications class.

    An "at_desk" notification is a message send to a library to notify that an
    item arrives AT_DESK. It's just the same than AVAILABILITY notification
    except that the notification isn't send to the patron but to the
    transaction library.

    As one of the purpose of this notification is to be printed, it should
    never be aggregated.
    """

    def get_template_path(self):
        """Get the template to use to render the notification."""
        return f"email/at_desk/{self.get_language_to_use()}.txt"

    def get_recipients_to(self):
        """Get notification recipient email addresses."""
        # At desk notification will be sent to the loan transaction library.
        if recipient := self.transaction_library.get_email(self.type):
            return [recipient]
        return None

    @classmethod
    def get_notification_context(cls, notifications=None):
        """Get the context to render the notification template."""
        context = {}
        notifications = notifications or []
        if not notifications:
            return context

        context["loans"] = []
        item_dumper = ItemNotificationDumper()
        patron_dumper = PatronNotificationDumper()
        for notification in notifications:
            # The notification is created on the request loan when it reaches
            # ITEM_AT_DESK. As only one loan of the item can be at desk, this
            # loan gives the pickup location and the requesting patron.
            loan = notification.loan
            creation_date = format_date_filter(
                notification.get("creation_date"),
                date_format="medium",
                locale=language_iso639_2to1(notification.get_language_to_use()),
            )
            request_expire_date = format_date_filter(
                loan.get("request_expire_date"),
                date_format="medium",
                locale=language_iso639_2to1(notification.get_language_to_use()),
            )
            # merge doc and item metadata preserving document key
            item_data = notification.item.dumps(dumper=item_dumper)
            doc_data = notification.document.dumps(dumper=document_title_dumper)
            doc_data = {**item_data, **doc_data}
            pickup_location = Location.get_record_by_pid(loan.get("pickup_location_pid")) or Location.get_record_by_pid(
                loan.get("transaction_location_pid")
            )
            request_patron = Patron.get_record_by_pid(loan.get("patron_pid"))

            loan_context = {
                "creation_date": creation_date,
                "document": doc_data,
                "pickup_name": pickup_location.get("pickup_name", pickup_location.get("name")),
                "request_expire_date": request_expire_date,
                "patron": request_patron.dumps(dumper=patron_dumper),
            }
            context["loans"].append(loan_context)

        return context
