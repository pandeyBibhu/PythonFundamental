import pytest
@pytest.fixture(scope="function")
def prework():
    print("This is scope function ")

@pytest.fixture(scope="module")
def preWorkWithScopeModule():
    print("This is scope module")

def test_MyfirstTest(preworkWithSession):
    print("\nThis is my first test using pytest!!\n");



def test_MySecondTest(prework):
    print("\nSecond test\n")


def test_MyThirdTest(preWorkWithScopeModule):
    print("Third test")
def test_MyFourthTest():
    print("Fourth test")
def test_FifthTest(preWorkWithScopeModule):
    print("Fifth test")    