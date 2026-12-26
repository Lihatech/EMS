from types import SimpleNamespace
from unittest.mock import patch

import pytest
from django.test import Client


@pytest.mark.django_db
def test_centrally_authorized_admin_can_sign_in_without_a_people_profile():
    client = Client()
    account = {
        "id": 900,
        "person_id": None,
        "person_code": None,
        "full_name": "LihaTech Admin",
        "email": "lihatech7070@gmail.com",
        "role": "ADMIN",
    }
    claims = {
        "sub": "admin-firebase-uid",
        "email": "lihatech7070@gmail.com",
        "auth_time": 1,
    }
    with (
        patch("apps.accounts.views.verify_token", return_value=claims),
        patch("apps.accounts.views.link_central_identity", return_value={"role": "admin"}),
        patch("apps.accounts.views.get_active_account", return_value=account),
        patch("apps.accounts.views.User.objects.get", return_value=SimpleNamespace(
            id=900, person_id=None, firebase_uid="admin-firebase-uid"
        )),
        patch("apps.accounts.views.login"),
    ):
        response = client.post("/google-login/", data={"id_token": "token"}, content_type="application/json")
    assert response.status_code == 200
    assert response.json()["ok"] is True
