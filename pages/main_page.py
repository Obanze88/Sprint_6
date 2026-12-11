import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from data import BASE_URL
from locators.main_page_locators import MainPageLocators


class MainPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открыть главную страницу')
    def open(self):
        self.driver.get(BASE_URL)

    @allure.step('Нажать на вопрос FAQ')
    def click_question(self, index):
        questions = self.driver.find_elements(
            *MainPageLocators.FAQ_QUESTIONS
        )
        question = questions[index]

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            question
        )

        WebDriverWait(self.driver, 5).until(
            lambda driver: question.is_displayed()
        )

        self.driver.execute_script(
            "arguments[0].click();",
            question
        )

    @allure.step('Получить текст ответа FAQ')
    def get_answer_text(self, index):
        answers = self.driver.find_elements(
            *MainPageLocators.FAQ_ANSWERS
        )

        WebDriverWait(self.driver, 5).until(
            lambda driver: answers[index].is_displayed()
        )

        return answers[index].text

    @allure.step('Нажать верхнюю кнопку Заказать')
    def click_order_button_top(self):
        self.driver.find_element(
            *MainPageLocators.ORDER_BUTTON_TOP
        ).click()

    @allure.step('Нажать нижнюю кнопку Заказать')
    def click_order_button_bottom(self):
        button = self.driver.find_element(
            *MainPageLocators.ORDER_BUTTON_BOTTOM
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            button
        )

        WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(
                MainPageLocators.ORDER_BUTTON_BOTTOM
            )
        ).click()

    @allure.step('Нажать на логотип Самоката')
    def click_scooter_logo(self):
        self.driver.find_element(
            *MainPageLocators.SCOOTER_LOGO
        ).click()

    @allure.step('Нажать на логотип Яндекса')
    def click_yandex_logo(self):
        self.driver.find_element(
            *MainPageLocators.YANDEX_LOGO
        ).click()

    @allure.step('Получить количество открытых окон')
    def get_windows_count(self):
        return len(self.driver.window_handles)

    @allure.step('Переключиться на новое окно')
    def switch_to_new_window(self):
        WebDriverWait(self.driver, 10).until(
            lambda driver: len(driver.window_handles) == 2
        )

        self.driver.switch_to.window(
            self.driver.window_handles[-1]
        )

        WebDriverWait(self.driver, 10).until(
            expected_conditions.url_contains('dzen.ru')
        )

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url