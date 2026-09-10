import pytest

@pytest.fixture(scope="session")
def preSetupWork():
    print("I Setup browser instance")

# Pytest automatically looks for functions that start with 'test_'
def test_my_website(preSetupWork):
    print("Running the actual test now!")