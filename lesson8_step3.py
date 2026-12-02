from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try: 
    link = "http://suninjuly.github.io/selects1.html"
    browser = webdriver.Chrome()
    browser.get(link)


    x_element = browser.find_element(By.CSS_SELECTOR, '[id="num1"]')
    y_element = browser.find_element(By.CSS_SELECTOR, '[id="num2"]')
    x = x_element.text
    y = y_element.text
    sum = int(x) + int(y)
    dropdown_element = browser.find_element(By.CSS_SELECTOR, '[id="dropdown"]')
    dropdown_element.click()
    sum_element = browser.find_element(By.CSS_SELECTOR, f'[value="{sum}"]')
    sum_element.click()
    submit_element = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    submit_element.click()
    #input_text_element = browser.find_element(By.CSS_SELECTOR, "#answer")
    # input_text_element.send_keys(y)
    # checkbox_element = browser.find_element(By.CSS_SELECTOR, "#robotCheckbox")
    # checkbox_element.click()
    # radiobutton_element = browser.find_element(By.CSS_SELECTOR, "#robotsRule")
    # radiobutton_element.click()
    # submit_element = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    # submit_element.click()
    
finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()
