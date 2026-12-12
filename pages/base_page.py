from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def wait_for_visible_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    def wait_for_clickable_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    def click_element(self, locator):
        self.wait_for_clickable_element(locator).click()

    def send_keys_to_element(self, locator, text):
        self.wait_for_visible_element(locator).send_keys(text)

    def get_current_url(self):
        return self.driver.current_url

    def get_windows_count(self):
        return len(self.driver.window_handles)

    def switch_to_new_window(self):
        WebDriverWait(self.driver, 10).until(
            lambda driver: len(driver.window_handles) == 2
        )

        self.driver.switch_to.window(
            self.driver.window_handles[-1]
        )