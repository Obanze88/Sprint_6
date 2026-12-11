import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators.order_page_locators import OrderPageLocators


class OrderPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполнить первую часть формы заказа')
    def fill_first_order_form(self, name, surname, address, metro, phone):
        self.driver.find_element(
            *OrderPageLocators.NAME_INPUT
        ).send_keys(name)

        self.driver.find_element(
            *OrderPageLocators.SURNAME_INPUT
        ).send_keys(surname)

        self.driver.find_element(
            *OrderPageLocators.ADDRESS_INPUT
        ).send_keys(address)

        metro_input = self.driver.find_element(
            *OrderPageLocators.METRO_INPUT
        )

        metro_input.click()
        metro_input.send_keys(metro)

        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_any_elements_located(
                OrderPageLocators.METRO_OPTIONS
            )
        )

        metro_input.send_keys(Keys.ARROW_DOWN)
        metro_input.send_keys(Keys.ENTER)

        phone_input = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.PHONE_INPUT
            )
        )

        phone_input.send_keys(phone)

    @allure.step('Нажать кнопку Далее')
    def click_next_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                OrderPageLocators.NEXT_BUTTON
            )
        ).click()

        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.DATE_INPUT
            )
        )

    @allure.step('Заполнить вторую часть формы заказа')
    def fill_second_order_form(self, date, comment):
        date_input = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.DATE_INPUT
            )
        )

        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                OrderPageLocators.RENT_PERIOD
            )
        ).click()

        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                OrderPageLocators.RENT_PERIOD_ONE_DAY
            )
        ).click()

        self.driver.find_element(
            *OrderPageLocators.BLACK_COLOR
        ).click()

        self.driver.find_element(
            *OrderPageLocators.COMMENT_INPUT
        ).send_keys(comment)

    @allure.step('Нажать кнопку Заказать')
    def click_order_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                OrderPageLocators.ORDER_BUTTON
            )
        ).click()

    @allure.step('Подтвердить заказ')
    def confirm_order(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                OrderPageLocators.CONFIRM_BUTTON
            )
        ).click()

    @allure.step('Проверить появление окна успешного заказа')
    def is_success_modal_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.SUCCESS_MODAL
            )
        ).is_displayed()