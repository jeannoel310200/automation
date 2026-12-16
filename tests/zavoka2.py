import time

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .config import get_settings

settings = get_settings()


driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)


FIRST_NAME_SELECTOR = "firstName"

LAST_NAME_SELECTOR = "lastName"

PROFESSION_SELECTOR = "profession"

OTHER_SELECTOR = "other"

EMAIL_SELECTOR = "email"

PASSWORD_SELECTOR = "password"

CONFIRM_PASSWORD_SELECTOR = "confirmPassword"

CHECK_BOX_SELECTOR = (
    "input[type='checkbox']"
)

BUTTON_XPATH_CREATE_AN_ACCOUNT = (
    "//button[@type='submit' or contains(translate(., 'SECONNTR', 'seconntr'), 'Créer un compte')]"
)

BUTTON_XPATH = (
    "//button[@type='submit' or contains(translate(., 'SECONNTR', 'seconntr'), 'connecter')]"
)

email = settings.zavoka_email
password = settings.zavoka_email_password
first_name = settings.zavoka_first_name
last_name = settings.zavoka_last_name


def run_auto():
    try:
        driver.get("https://zavoka.holy-dev.mg/")

        time.sleep(2)
        print("URL :", driver.current_url)
        print("Titre :", driver.title)

        create_an_account_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, BUTTON_XPATH_CREATE_AN_ACCOUNT)
            )
        )
        create_an_account_button.click()

        first_name_field = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, FIRST_NAME_SELECTOR))
        )

        last_name_field = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, LAST_NAME_SELECTOR))
        )

        email_field = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, EMAIL_SELECTOR))
        )
        password_field = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, PASSWORD_SELECTOR))
        )


        email_field.clear()
        email_field.send_keys(email)

        password_field.clear()
        password_field.send_keys(password)

        first_name_field.clear()
        first_name_field.send_keys(first_name)

        last_name_field.clear()
        last_name_field.send_keys(last_name)
        


        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, BUTTON_XPATH)))
        login_button.click()

        while True:
            time.sleep(1)

    except TimeoutException:
        # Sauvegarde ce que Selenium voit vraiment, pour trouver les bons sélecteurs
        driver.save_screenshot("debug_login.png")
        with open("debug_login.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("Élément introuvable. Fichiers créés : debug_login.png et debug_login.html")
        print("URL :", driver.current_url)

    except KeyboardInterrupt:
        print("\nArrêt demandé avec Ctrl + C.")

    finally:
        driver.quit()


if __name__ == "__main__":
    run_auto()


