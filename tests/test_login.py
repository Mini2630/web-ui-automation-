from pages.login_pages import LoginPage
from pages.dashboard_pages import DashboardPage
from utils.logger import get_logger
import time

logger = get_logger()

def test_valid_login(driver, config):
    logger.info("Starting login test")
    login_page = LoginPage(driver)
    login_page.load(config["base_url"])
    login_page.login(config["username"], config["password"])

    dashboard_page = DashboardPage(driver)
    time.sleep(2)  # better: use explicit waits
    header = dashboard_page.get_dashboard_header()

    logger.info(f"Dashboard header: {header}")
    assert "Dashboard" in header
    