from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()


driver.get("http://localhost:3000/best")

repeats = int(input("How many times do you want to repeat: "))

for i in range(0,repeats):

    driver.find_element(By.ID, "firstname").send_keys("zeiniddin")
    driver.find_element(By.ID, "lastname").send_keys("ft")
    driver.find_element(By.ID, "scripting").click()
    driver.find_element(By.ID, "reason").send_keys("has the best lectors")

    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "btn-primary"))
    )
    submit_button.click()
    if i < repeats - 1:
        back_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "btn-secondary"))
        )
        back_button.click()


input("Press Enter to close...")

driver.quit()
