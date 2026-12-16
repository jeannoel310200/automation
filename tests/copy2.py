import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .config import get_settings

settings = get_settings()

driver = webdriver.Chrome()
driver.get("https://zavoka.holy-dev.mg/")
wait = WebDriverWait(driver, 10)


def run_auto():
    try:
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Créer un compte')]")
            )
        ).click()

        wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[placeholder='Léa']")
            )
        ).send_keys(settings.first_name)

        driver.find_element(
            By.CSS_SELECTOR, "input[placeholder='Fontaine']"
        ).send_keys(settings.last_name)

        driver.find_element(
            By.CSS_SELECTOR, "input[placeholder='Développeur']"
        ).send_keys(settings.profession)

        driver.find_element(
            By.XPATH, "//*[contains(text(), 'Sélectionner')]"
        ).click()

        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//*[text()='Homme']"))
        ).click()

        driver.find_element(
            By.CSS_SELECTOR, "input[placeholder='vous@exemple.com']"
        ).send_keys(settings.email)

        champs_mdp = driver.find_elements(
            By.CSS_SELECTOR, "input[placeholder='8 caractères minimum']"
        )
        champs_mdp[0].send_keys(settings.password)
        champs_mdp[1].send_keys(settings.password)


        checkbox = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[contains(text(), \"J'accepte les conditions\")]/preceding::*[self::input[@type='checkbox'] or @role='checkbox'][1]")
            )
        )
        driver.execute_script("arguments[0].click();", checkbox)


        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Rejoindre Zavoka')]")
            )
        ).click()


        print("Inscription terminée. Appuyez sur Ctrl + C dans le terminal pour fermer.")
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
