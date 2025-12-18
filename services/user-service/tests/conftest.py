import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient


SERVICE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SERVICE_ROOT))

from app.main import app


@pytest.fixture 
def client():
    return TestClient(app)


