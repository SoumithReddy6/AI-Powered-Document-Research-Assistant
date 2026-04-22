import os
import sys
from pathlib import Path

import pytest


BACKEND_DIR = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django


django.setup()


@pytest.fixture(autouse=True)
def mock_rq_enqueue(monkeypatch):
    from api import views

    monkeypatch.setattr(views, "enqueue", lambda func, *args, **kwargs: None)
