import allure
import pytest

from pages.main_page import MainPage
from data import FAQ_DATA


class TestQuestions:

    @allure.title('Проверка ответа в разделе Вопросы о важном')
    @pytest.mark.parametrize('index, question, expected_answer', [
        (index, question, answer)
        for index, (question, answer) in enumerate(FAQ_DATA)
    ])
    def test_faq_answer(self, driver, index, question, expected_answer):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_question(index)

        actual_answer = main_page.get_answer_text(index)

        assert actual_answer == expected_answer