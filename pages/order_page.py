import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Заполнить первую часть формы заказа')
    def fill_first_order_form(self, name, surname, address, metro, phone):
        self.send_keys_to_element(
            OrderPageLocators.NAME_INPUT,
            name
        )

        self.send_keys_to_element(
            OrderPageLocators.SURNAME_INPUT,
            surname
        )

        self.send_keys_to_element(
            OrderPageLocators.ADDRESS_INPUT,
            address
        )

        metro_input = self.find_element(
            OrderPageLocators.METRO_INPUT
        )

        metro_input.click()
        metro_input.send_keys(metro)

        metro_option = WebDriverWait(self.driver, 10).until(
            lambda driver: next(
                (
                    option
                    for option in driver.find_elements(
                        *OrderPageLocators.METRO_OPTIONS
                    )
                    if option.text == metro
                ),
                False
            )
        )

        WebDriverWait(self.driver, 10).until(
            lambda driver: metro_option.is_displayed()
            and metro_option.is_enabled()
        )

        metro_option.click()

        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.find_element(
                *OrderPageLocators.METRO_INPUT
            ).get_attribute('value') == metro
        )

        self.send_keys_to_element(
            OrderPageLocators.PHONE_INPUT,
            phone
        )

    @allure.step('Нажать кнопку Далее')
    def click_next_button(self):
        self.click_element(
            OrderPageLocators.NEXT_BUTTON
        )

        self.wait_for_visible_element(
            OrderPageLocators.DATE_INPUT
        )

    @allure.step('Заполнить вторую часть формы заказа')
    def fill_second_order_form(self, date, comment):
        date_input = self.wait_for_visible_element(
            OrderPageLocators.DATE_INPUT
        )

        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

        self.click_element(
            OrderPageLocators.RENT_PERIOD
        )

        self.click_element(
            OrderPageLocators.RENT_PERIOD_ONE_DAY
        )

        self.click_element(
            OrderPageLocators.BLACK_COLOR
        )

        self.send_keys_to_element(
            OrderPageLocators.COMMENT_INPUT,
            comment
        )

    @allure.step('Нажать кнопку Заказать')
    def click_order_button(self):
        self.click_element(
            OrderPageLocators.ORDER_BUTTON
        )

    @allure.step('Подтвердить заказ')
    def confirm_order(self):
        self.click_element(
            OrderPageLocators.CONFIRM_BUTTON
        )

    @allure.step('Проверить появление окна успешного заказа')
    def is_success_modal_displayed(self):
        return self.wait_for_visible_element(
            OrderPageLocators.SUCCESS_MODAL
        ).is_displayed()