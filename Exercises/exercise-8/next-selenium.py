from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Initialize WebDriver
driver = webdriver.Chrome()  # Or webdriver.Firefox()

# Open the webpage
driver.get("http://localhost:3000/next")  # Replace with actual URL

# Click the button 500 times with proper handling
for i in range(1, 500):  # 1 to 500
    # Wait for the button to be clickable again
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "nextPage"))
    )
    button.click()

# Keep browser open until user presses Enter
input("Press Enter to close...")

# Close the browser
driver.quit()
