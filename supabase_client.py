import os
from supabase import create_client, Client

SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://rfbayzcgceiyxdmxaoml.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJmYmF5emNnY2VpeXhkbXhhb21sIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU0MzExNDMsImV4cCI6MjA5MTAwNzE0M30.ydhV6XhQowpGWoarjVfDz25kIFLrXr2UxkEWRXiLz70")
# Clé administrateur : uniquement dans les variables d'environnement de Render, jamais dans le code
SUPABASE_SERVICE_KEY = os.environ.get("SUPABASE_SERVICE_KEY", "")


class _Supabase:
    """auth  -> nouveau client public à chaque appel (aucune session partagée entre utilisateurs)
    table -> client serveur avec la clé service_role (contourne la RLS, côté serveur uniquement)"""

    def __init__(self):
        self._data = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY or SUPABASE_KEY)

    @property
    def auth(self):
        return create_client(SUPABASE_URL, SUPABASE_KEY).auth

    def table(self, name):
        return self._data.table(name)


_sb = None


def get_supabase():
    global _sb
    if _sb is None:
        _sb = _Supabase()
    return _sb
