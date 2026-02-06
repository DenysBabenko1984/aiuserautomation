#!/usr/bin/env python3
"""
Opens Chrome, navigates to ChatGPT in a new tab, and asks about the weather in San Francisco.
"""

import time

import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

CHATGPT_URL = "https://chat.openai.com"
WEATHER_PROMPT = "What's the weather like in San Francisco?"
WAIT_TIMEOUT = 30
LOGIN_PAUSE = 15  # seconds to log in if needed


def main() -> None:
    print("Starting Chrome (undetected)...")
    options = uc.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = uc.Chrome(options=options)

    try:
        print("Opening ChatGPT...")
        driver.get(CHATGPT_URL)

        print(f"Waiting up to {LOGIN_PAUSE}s for you to log in if needed...")
        time.sleep(LOGIN_PAUSE)

        print("Looking for the message input...")
        wait = WebDriverWait(driver, WAIT_TIMEOUT)
        try:
            textarea = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea#prompt-textarea"))
            )
        except Exception:
            textarea = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea"))
            )

        textarea.click()
        textarea.send_keys(WEATHER_PROMPT)
        textarea.send_keys(Keys.ENTER)

        print("Sent question to ChatGPT:", WEATHER_PROMPT)
        print("Leaving browser open. Close it when done.")
        input("Press Enter to close the browser...")
    except Exception as e:
        print("Error:", e)
        input("Press Enter to close the browser...")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
