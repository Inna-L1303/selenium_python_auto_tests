import math
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

browser = webdriver.Chrome()
browser.get("http://suninjuly.github.io/explicit_wait2.html")

try:
    # Ждём, пока цена станет 100$
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "100")
    )

    # Кликаем кнопку Book
    browser.find_element(By.ID, "book").click()

    # Прокручиваем страницу вниз, чтобы input был виден
    browser.execute_script("window.scrollBy(0, 200);")

    # Берём x
    x = browser.find_element(By.ID, "input_value").text

    # Считаем ответ и приводим к целому числу
    answer = str(math.log(abs(12 * math.sin(int(x)))))
    print(answer)

    # Вводим ответ
    browser.find_element(By.ID, "answer").send_keys(answer)

    # Отправляем форму
    browser.find_element(By.ID, "solve").click()

finally:
    time.sleep(10)
    browser.quit()