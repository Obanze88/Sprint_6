from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Имя']"
    )

    SURNAME_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Фамилия']"
    )

    ADDRESS_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Адрес: куда привезти заказ']"
    )

    METRO_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Станция метро']"
    )

    METRO_OPTIONS = (
        By.CSS_SELECTOR,
        "button.select-search__option"
    )

    PHONE_INPUT = (
        By.XPATH,
        ".//input[contains(@placeholder, 'Телефон')]"
    )

    NEXT_BUTTON = (
        By.XPATH,
        ".//button[text()='Далее']"
    )

    DATE_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Когда привезти самокат']"
    )

    RENT_PERIOD = (
        By.CLASS_NAME,
        'Dropdown-placeholder'
    )

    RENT_PERIOD_ONE_DAY = (
        By.XPATH,
        ".//div[text()='сутки']"
    )

    BLACK_COLOR = (
        By.ID,
        'black'
    )

    GREY_COLOR = (
        By.ID,
        'grey'
    )

    COMMENT_INPUT = (
        By.XPATH,
        ".//input[@placeholder='Комментарий для курьера']"
    )

    ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']"
    )

    CONFIRM_BUTTON = (
        By.XPATH,
        ".//button[text()='Да']"
    )

    SUCCESS_MODAL = (
        By.XPATH,
        ".//div[contains(text(), 'Заказ оформлен')]"
    )