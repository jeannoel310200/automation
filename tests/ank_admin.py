import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .config import get_settings

settings = get_settings()

driver = webdriver.Chrome()
driver.get("https://ank.soara.mg/")
wait = WebDriverWait(driver, 10)


def run_auto():
    try:
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Se connecter')]")
            )
        ).click()

        wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[placeholder='admin@exemple.com']")
            )
        ).send_keys(settings.first_name)

        champs_mdp = driver.find_elements(
            By.CSS_SELECTOR, "input[placeholder='********']"
        )
        champs_mdp.send_keys(settings.password)

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Rejoindre Zavoka')]")
            )
        ).click()

        print("Admin arrive sur ça page")
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nFermeture demandée...")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        driver.quit()


if __name__ == "__main__":
    run_auto()
