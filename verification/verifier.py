"""Vérification interactive du TP12 sur une instance locale de démonstration."""
import json
import os
import sys
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

base_url = os.environ.get("TP12_BASE_URL", "http://127.0.0.1:18062").rstrip("/")
if urlsplit(base_url).hostname not in {"127.0.0.1", "localhost", "::1"}:
    sys.exit("Utilisez une instance locale pour les comptes de démonstration.")


def check(label, route, expected, payload=None, token=None):
    headers = {}
    if payload is not None:
        payload = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    if token is not None:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(base_url + route, data=payload, headers=headers)
    try:
        with urlopen(request, timeout=10) as response:
            status, body = response.status, response.read()
    except HTTPError as error:
        status, body = error.code, b""
    print(f"{'OK' if status == expected else 'ÉCHEC'} | {status} | {label}")
    if status != expected:
        sys.exit(1)
    return json.loads(body) if body else {}


def login(username, password):
    result = check(f"Connexion {username}", "/api/auth/login", 200,
                   {"username": username, "password": password})
    assert result["username"] == username and result["type"] == "Bearer"
    return result["token"]


check("Profil sans jeton", "/api/user/profile", 401)
check("Profil avec jeton mal formé", "/api/user/profile", 401, token="jeton-invalide")
check("Identifiants incomplets", "/api/auth/login", 400, {"username": "lab_user"})
check("Mot de passe incorrect", "/api/auth/login", 401,
      {"username": "lab_user", "password": "incorrect"})
user_token = login("lab_user", os.environ["TP12_USER_PASSWORD"])
profile = check("Profil utilisateur authentifié", "/api/user/profile", 200, token=user_token)
assert profile["username"] == "lab_user"
check("Accès administrateur refusé au rôle USER", "/api/admin/status", 403, token=user_token)
admin_token = login("lab_admin", os.environ["TP12_ADMIN_PASSWORD"])
admin = check("Accès administrateur autorisé", "/api/admin/status", 200, token=admin_token)
assert admin["status"] == "admin-access"
