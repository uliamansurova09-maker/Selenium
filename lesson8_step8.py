import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

try:
    link = "http://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # Заполняем обязательные текстовые поля
    input_first_element = browser.find_element(By.CSS_SELECTOR, 'input[name="firstname"]')
    input_first_element.send_keys("Ivan")
    input_last_element = browser.find_element(By.CSS_SELECTOR, 'input[name="lastname"]')
    input_last_element.send_keys("Petrov")
    input_mail_element = browser.find_element(By.CSS_SELECTOR, 'input[name="email"]')
    input_mail_element.send_keys("test@example.com")

    # Получаем путь к текущей директории и создаем пустой файл file.txt
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, "file.txt")

    # Находим элемент загрузки файла и отправляем путь к созданному файлу
    file_input_element = browser.find_element(By.CSS_SELECTOR, "#file")
    file_input_element.send_keys(file_path)

    # Нажимаем кнопку Submit
    submit_element = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    submit_element.click()

    # Пауза, чтобы успеть скопировать число из alert-окна
    time.sleep(10)

finally:
    # Удаляем временный файл и закрываем браузер
    if os.path.exists(file_path):       
        os.remove(file_path)
    browser.quit()
