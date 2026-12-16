import time
import traceback
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .config import get_settings

settings = get_settings()

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://ank.soara.mg/")
wait = WebDriverWait(driver, 10)

BTN_LOGIN=(
    "//button[contains(., 'Se connecter')]"
)

EMAIL_SELECTOR=(
    "input[placeholder='admin@exemple.com']"
)

PASSWORD_SELECTOR=(
    "input[type='password']"
)

BTN_SUBMIT = (
    "//button[contains(@class, 'submit')][contains(., 'Se connecter')]"
)


def run_auto():
    try:
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, BTN_LOGIN)
            )
        ).click()

        email_field = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, EMAIL_SELECTOR))
        )
        password_field = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, PASSWORD_SELECTOR))
        )

        email_field.clear()
        email_field.send_keys(settings.admin_email)
        password_field.clear()
        password_field.send_keys(settings.admin_password)

        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, BTN_SUBMIT)))
        login_button.click()


        print("Admin arrive sur ça page.")
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nFermeture demandée...")
    except Exception:
        traceback.print_exc()
    finally:
        driver.quit()
    

if __name__ == "__main__":
    run_auto()
