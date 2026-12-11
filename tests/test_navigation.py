import allure

from pages.main_page import MainPage
from data import BASE_URL


class TestNavigation:

    @allure.title('Проверка перехода по логотипу Самоката')
    def test_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)

        main_page.open()
        main_page.click_order_button_top()
        main_page.click_scooter_logo()

        assert main_page.get_current_url() == BASE_URL

    @allure.title('Проверка перехода по логотипу Яндекса')
    def test_yandex_logo_opens_new_window(self, driver):
        main_page = MainPage(driver)

        main_page.open()

        windows_before = main_page.get_windows_count()

        main_page.click_yandex_logo()
        main_page.switch_to_new_window()

        windows_after = main_page.get_windows_count()

        assert windows_after > windows_before
        assert 'dzen.ru' in main_page.get_current_url()