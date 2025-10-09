import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
    })
    options.add_argument("--incognito")
    options.add_argument("--headless")
    d = webdriver.Chrome(options=options)
    yield d
    d.quit()
