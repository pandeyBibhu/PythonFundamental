import pytest
@pytest.fixture(scope='session')
def preworkWithSession():
    print("I am the Session scope\n")
    yield
    print("\nAfter session scope\n")