from selenium import webdriver 
from selenium.webdriver.common.by import By
import time

import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

link = "http://suninjuly.github.io/redirect_accept.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    button_element = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    button_element.click()
    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)

    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    y = calc(x)
    input_text_element = browser.find_element(By.CSS_SELECTOR, "#answer")
    input_text_element.send_keys(y)
    button2_element = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    button2_element.click()

    

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()
