import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATA


class TestOrder:

    @allure.title('Проверка позитивного сценария заказа самоката')
    @pytest.mark.parametrize('order_data, button_type', [
        (ORDER_DATA[0], 'top'),
        (ORDER_DATA[1], 'bottom')
    ])
    def test_positive_order(self, driver, order_data, button_type):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()

        if button_type == 'top':
            main_page.click_order_button_top()
        else:
            main_page.click_order_button_bottom()

        order_page.fill_first_order_form(
            order_data['name'],
            order_data['surname'],
            order_data['address'],
            order_data['metro'],
            order_data['phone']
        )

        order_page.click_next_button()

        order_page.fill_second_order_form(
            order_data['date'],
            order_data['comment']
        )

        order_page.click_order_button()
        order_page.confirm_order()

        assert order_page.is_success_modal_displayed()