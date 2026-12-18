import pytest

# No scope is specified, so this fixture defaults to scope="function".
# It executes once before every test that requests the fixture.
@pytest.fixture
def prework():
    print("This is prework module")

# Test functions must start with "test_" and can accept fixture names as arguments.
def test_MyfirstTest(preworkWithSession):
    print("\nThis is my first test using pytest!!\n");



def test_MySecondTest(prework):
    print("\nSecond test\n")


