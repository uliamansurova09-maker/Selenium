from selenium import webdriver
from selenium.webdriver.common.by import By
import time

import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

try: 
    link = "http://suninjuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    # Открыть страницу https://SunInJuly.github.io/execute_script.html.
    browser.get(link)


    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")

    # Считать значение для переменной x.
    x = x_element.text
    
    # Посчитать математическую функцию от x.
    y = calc(x)
    # Проскроллить страницу вниз.

    # Ввести ответ в текстовое поле.
    input_text_element = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_text_element.send_keys(y)
    
    browser.execute_script("return arguments[0].scrollIntoView(true);", input_text_element)
    # Выбрать checkbox "I'm the robot".
    checkbox_element = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    checkbox_element.click()

    # Переключить radiobutton "Robots rule!".
    radiobutton_element = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    radiobutton_element.click()

    # Нажать на кнопку "Submit".
    submit_element = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    submit_element.click()
    
finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()