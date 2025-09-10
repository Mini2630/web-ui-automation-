from pages.login_pages import LoginPage
from pages.dashboard_pages import DashboardPage
from pages.add_employee_page import AddEmployeePage
from utils.db_utils import DBUtils
from utils.logger import get_logger

logger = get_logger()

def test_add_employee_and_validate_db(driver, config):
    logger.info("Starting Add Employee test")

    # Step 1: Login
    login_page = LoginPage(driver)
    login_page.load(config["base_url"])
    login_page.login(config["username"], config["password"])

    # Step 2: Navigate to Add Employee
    add_employee_page = AddEmployeePage(driver)
    add_employee_page.open_add_employee()

    # Test data
    first_name = "TestUser"
    last_name = "Automation"

    # Step 3: Add Employee via UI
    add_employee_page.add_employee(first_name, last_name)
    logger.info(f"Employee {first_name} {last_name} added via UI")

    # Step 4: Validate in DB
    db = DBUtils(
        host="localhost",
        user="root",
        password="yourpassword",
        database="orangehrm"
    )
    result = db.fetch_employee(first_name, last_name)
    db.close()

    logger.info(f"DB result: {result}")
    assert result is not None, "Employee not found in DB!"
    assert result["emp_firstname"] == first_name
    assert result["emp_lastname"] == last_name
