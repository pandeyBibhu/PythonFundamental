import pytest

# A fixture is reusable setup/teardown code.
# scope="session" executes once per pytest session.
@pytest.fixture(scope='session')
def preworkWithSession():
    print("I am the Session scope\n")
    # Code before yield runs during setup.
    yield
    # Code after yield runs during teardown.
    print("\nAfter session scope\n")