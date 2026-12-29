import time

from selenium import webdriver
from selenium.common import JavascriptException
from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
import pyautogui

driver = webdriver.Chrome()
driver.fullscreen_window()

action = ActionChains(driver)


def get_word(word: str) -> None:
    driver.get(f"https://en.wikipedia.org/wiki/{word}")

    time.sleep(2)

    action.key_down(Keys.COMMAND).send_keys("f").key_up(Keys.COMMAND).perform()

    pyautogui.typewrite(word)

    zoom_to()

    time.sleep(.5)

    driver.save_screenshot(f"{word}.png")


def zoom_to() -> None:
    driver.execute_script("document.body.style.zoom = '1.5'")

def main() -> None:
    get_word("Hi")

    time.sleep(1)

    driver.quit()


if __name__ == "__main__":
    main()

