import pytest

# Fixture syntax: @pytest.fixture optionally receives a scope.
# A test function receives setup data or cleanup behavior through fixture arguments.
@pytest.fixture
def prework():
    print("This is prework module")



def test_MyfirstTest(preworkWithSession):
    print("\nThis is my first test using pytest!!\n");



def test_MySecondTest(prework):
    print("\nSecond test\n")


