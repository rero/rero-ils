# SPDX-FileCopyrightText: Fondation RERO+
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Tests UI view for documents."""

from flask import url_for


def test_documents_detailed_view(client, loc_public_martigny, document):
    """Test document detailed view."""
    # check redirection
    res = client.get(url_for("invenio_records_ui.doc", viewcode="global", pid_value="doc1"))
    assert res.status_code == 200


def test_cover_image_macro(app):
    """Test the cover image has a placeholder to display when it cannot be loaded."""
    cover_image = app.jinja_env.get_template("rero_ils/macros/macro.html").make_module().cover_image
    document = {"type": [{"main_type": "docmaintype_book"}]}
    placeholder = "/static/images/icon_docmaintype_book.svg"
    cover_url = "https://example.com/cover.jpg"

    with app.test_request_context():
        html = cover_image(document)
        assert 'alt="Cover"' in html
        assert f'src="{placeholder}"' in html
        assert "data-placeholder" not in html

        document["electronicLocator"] = [{"type": "relatedResource", "content": "coverImage", "url": cover_url}]
        html = cover_image(document)
        assert f'src="{cover_url}" data-placeholder="{placeholder}"' in html


def tests_document_item_filter_detailed_view(client, loc_public_martigny, document):
    """Test document detailed view with items filter."""
    res = client.get(url_for("invenio_records_ui.doc", viewcode="org1", pid_value="doc1"))
    assert res.status_code == 200


def tests_document_export_formats(client, document):
    """Test document export view format."""
    for _format in ["json", "ris"]:
        res = client.get(
            url_for(
                "invenio_records_ui.doc_export",
                viewcode="global",
                pid_value=document.pid,
                format=_format,
            )
        )
        assert res.status_code == 200
