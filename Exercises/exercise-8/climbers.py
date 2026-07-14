from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import json
import os

data_file = "mountain_data.json"


def load_data():
    """Load mountain data from a JSON file, or create an empty dictionary if not found."""
    try:
        with open("mountain_data.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_data(data):
    with open("mountain_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def start_driver(quiz_url, wiki_url):
    driver = webdriver.Chrome()
    driver.get(quiz_url)
    driver.execute_script(f"window.open('{wiki_url}', '_blank');")
    return driver


def get_mountain_name(driver):
    driver.switch_to.window(driver.window_handles[0])
    element = driver.find_element(By.TAG_NAME, "h2")
    return element.text


def get_answer_from_wiki(driver, mountain_name, data):
    driver.switch_to.window(driver.window_handles[1])

    if mountain_name in data:
        return data[mountain_name]

    search_box = driver.find_element(By.NAME, "search")
    search_bar.clear()
    search_box.send_keys(mountain_name)
    search_bar.send_keys(Keys.RETURN)

    time.sleep(2)  # Wait for page to load
    try:
        # Adjust XPATH based on Wikipedia table structure
        ascender_element = driver.find_element(By.XPATH,
                                               "//table[contains(@class, 'wikitable')]//tr[td[contains(text(), '{}')]]/td[3]".format(
                                                   mountain_name))
        ascender_name = ascenders.text.strip()
        data[mountain_name] = ascender_name  # Save for future use
        save_data(data)
        return ascender_name
    except:
        return input(f"Enter the first ascender for {mountain_name}: ")


def submit_answer(driver, answer):
    driver.switch_to.window(driver.window_handles[0])
    answer_input = driver.find_element(By.CLASS_NAME, "form-control-lg")  # Update selector
    answer_input.send_keys(answer)
    submit_button = driver.find_element(By.CLASS_NAME, "btn-lg")  # Update selector
    submit_button.click()


def check_winner(driver):
    return "Winner" in driver.title


data = load_data()


def main():
    global data
    quiz_url = "http://localhost:3000/climbers"  # Replace with actual quiz URL
    wiki_url = "https://en.wikipedia.org/wiki/List_of_first_ascents_of_mountain_summits"
    driver = start_driver(quiz_url, wiki_url)

    try:
        while True:
            mountain_name = get_mountain_name(driver)
            answer = get_first_ascender(driver)

            if mountain_name not in data:
                data[mountain_name] = answer  # Save for future use
                save_data(data)

            submit_answer(driver, answer)
            time.sleep(2)

            if "Winner" in driver.title:
                print("🎉 You won!")
                break
    except Exception as e:
        print(f"An error occurred: {e}")

    input("Press Enter to close...")
    driver.quit()


if __name__ == "__main__":
    main()
