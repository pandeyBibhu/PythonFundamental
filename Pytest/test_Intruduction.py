import pytest
@pytest.fixture
def prework():
    print("This is prework module")



def test_MyfirstTest(preworkWithSession):
    print("\nThis is my first test using pytest!!\n");



def test_MySecondTest(prework):
    print("\nSecond test\n")


