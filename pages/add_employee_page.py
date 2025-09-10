from selenium.webdriver.common.by import By
from utils.waits import Waits 

class AddEmployeePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)
        self.pim_menu = (By.XPATH, "//span[text()='PIM']")
        self.add_employee_btn = (By.LINK_TEXT, "Add Employee")
        self.first_name_input = (By.NAME, "firstName")
        self.last_name_input = (By.NAME, "lastName")
        self.save_btn = (By.XPATH, "//button[@type='submit']")

    def open_add_employee(self):
        self.wait.until_clickable(self.pim_menu).click()
        self.wait.until_clickable(self.add_employee_btn).click()

    def add_employee(self, first_name, last_name):
        self.wait.until_visible(self.first_name_input).send_keys(first_name)
        self.wait.until_visible(self.last_name_input).send_keys(last_name)
        self.wait.until_clickable(self.save_btn).click()
