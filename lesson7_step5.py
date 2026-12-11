import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import math

# Отключаем прокси для локальных соединений (частая причина ConnectionResetError)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"
os.environ["no_proxy"] = "127.0.0.1,localhost"

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Инициализация браузера с автоподтяжкой драйвера
    browser = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    link = "https://suninjuly.github.io/math.html"
    browser.get(link)

    # Считываем значение x (исправленный селектор!)
    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text

    # Считаем функцию
    y = calc(x)

    # Вводим ответ
    input_element = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_element.send_keys(y)

    # Отмечаем checkbox
    checkbox_element = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    checkbox_element.click()

    # Выбираем radiobutton
    radiobutton_element = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    radiobutton_element.click()

    # Нажимаем Submit
    submit_element = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    submit_element.click()

    # Если появится алерт — принимаем его (опционально)
    try:
        alert = browser.switch_to.alert
        alert.accept()
    except Exception:
        pass

    time.sleep(10) # Теперь эта строка сработает — модуль time импортирован

finally:
    time.sleep(30)  # Пауза перед закрытием, чтобы ты успел увидеть результат
    browser.quit()
