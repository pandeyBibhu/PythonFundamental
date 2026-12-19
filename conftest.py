import pytest
@pytest.fixture(scope='session')
def preworkWithSession():
    print("I am the Session scope\n")
    yield
    print("\nAfter session scope\n")

import pytest


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
  return {
      **browser_type_launch_args,
      "args": ["--start-maximized"],
  }


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
  return {
      **browser_context_args,
      "no_viewport": True,
  }
