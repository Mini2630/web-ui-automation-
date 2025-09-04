import pytest
import json
from selenium import webdriver

@pytest.fixture(scope="session")
def config():
    with open("utils/config.json") as f:
        return json.load(f)

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
