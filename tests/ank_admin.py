import time

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .config import get_settings

settings = get_settings()

email = settings.email
password = settings.password

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

# Sélecteurs tolérants : on essaie plusieurs attributs possibles
EMAIL_SELECTOR = (
    "input[type='email'], input[name='email'], input[id*='email' i], "
    "input[placeholder*='mail' i], input[autocomplete='username']"
)
PASSWORD_SELECTOR = "input[type='password']"
BUTTON_XPATH = (
    "//button[@type='submit' or contains(translate(., 'SECONNTR', 'seconntr'), 'connecter')]"
)

def run_auto():
    try:
        driver.get("https://ank.soara.mg/login")

        time.sleep(2)
        print("URL :", driver.current_url)
        print("Titre :", driver.title)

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


