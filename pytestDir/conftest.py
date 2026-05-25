import pytest


@pytest.fixture(scope="session")
def preSetupWork():
    pytest.importorskip("selenium")

