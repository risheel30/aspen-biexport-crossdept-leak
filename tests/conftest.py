import pytest
from fastapi.testclient import TestClient

from biexport import store
from biexport.app import app


@pytest.fixture(autouse=True)
def _reset_state():
    store.reset()
    yield
    store.reset()


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def auth_nidhi():
    return {"Authorization": "Bearer tok-nidhi"}


@pytest.fixture
def auth_karan():
    return {"Authorization": "Bearer tok-karan"}


@pytest.fixture
def auth_varun():
    return {"Authorization": "Bearer tok-varun"}


@pytest.fixture
def auth_divya():
    return {"Authorization": "Bearer tok-divya"}
