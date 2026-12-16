import time
from datetime import datetime

from selenium import webdriver
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

from .config import get_settings

settings = get_settings()

BASE_EMAIL = settings.zavoka_email
PASSWORD = settings.zavoka_email_password

BASE_URL = "https://zavoka.holy-dev.mg"

# Données du formulaire (profil de test)
FIRST_NAME = "Test"
LAST_NAME = "Selenium"
PROFESSION = "Développeur"
OTHER = "Compte créé par test IHM"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZÉÈÊ"
LOWER = "abcdefghijklmnopqrstuvwxyzéèê"


# ---------------------------------------------------------------- helpers
def unique_email(base: str) -> str:
    """test@mail.com -> test+20261215205500@mail.com (évite 'email déjà utilisé')."""
    local, domain = base.split("@", 1)
    return f"{local}+{datetime.now():%Y%m%d%H%M%S}@{domain}"


def label_input(label: str):
    """Input qui suit un <label> contenant `label` (insensible à la casse/accents ÉÈ)."""
    xpath = (
        f"//label[contains(translate(normalize-space(.), '{UPPER}', '{LOWER}'), "
        f"'{label.lower()}')]/following::input[1]"
    )
    return (By.XPATH, xpath)


def first_visible(locators, timeout=20):
    """Essaie plusieurs locators et renvoie le premier élément visible."""
    end = time.time() + timeout
    while time.time() < end:
        for by, value in locators:
            for el in driver.find_elements(by, value):
                if el.is_displayed():
                    return el
        time.sleep(0.3)
    raise TimeoutException(f"Aucun élément visible pour : {locators}")


def safe_click(el):
    """Scroll + clic ; bascule en clic JS si la navbar flottante intercepte le clic."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
    time.sleep(0.3)
    try:
        el.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", el)


def type_in(el, value):
    el.clear()
    el.send_keys(value)


# ------------------------------------------------------- accès aux champs
def get_first_name():
    return first_visible([
        (By.CSS_SELECTOR, "input[name*='first' i], input[name*='prenom' i], input[id*='prenom' i]"),
        label_input("prénom"),
        (By.CSS_SELECTOR, "input[placeholder='Léa']"),
    ])


def get_last_name():
    return first_visible([
        (By.CSS_SELECTOR, "input[name*='last' i], input[name='nom'], input[id='nom']"),
        label_input("nom"),
        (By.CSS_SELECTOR, "input[placeholder='Fontaine']"),
    ])


def get_profession():
    return first_visible([
        (By.CSS_SELECTOR, "input[name*='profession' i], input[id*='profession' i]"),
        label_input("profession"),
        (By.CSS_SELECTOR, "input[placeholder='Développeur']"),
    ])


def get_other():
    return first_visible([
        (By.CSS_SELECTOR, "input[name*='autre' i], input[name*='other' i]"),
        label_input("autre"),
        (By.CSS_SELECTOR, "input[placeholder*='Autre' i]"),
    ])


def get_email():
    return first_visible([
        (By.CSS_SELECTOR, "input[type='email'], input[name='email'], input[id*='email' i], "
                          "input[placeholder*='exemple.com' i]"),
    ])


def get_passwords():
    """Deux champs password : [0] = mot de passe, [1] = confirmation."""
    wait.until(lambda d: len([e for e in d.find_elements(By.CSS_SELECTOR, "input[type='password']")
                              if e.is_displayed()]) >= 2)
    return [e for e in driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
            if e.is_displayed()]


def choose_sex(index=1):
    """<select> natif si possible, sinon liste déroulante personnalisée."""
    try:
        el = first_visible([(By.CSS_SELECTOR, "select")], timeout=3)
        Select(el).select_by_index(index)
    except TimeoutException:
        trigger = first_visible([
            (By.XPATH, "//*[@role='combobox' or @role='button' or self::button]"
                       "[contains(., 'Sélectionner')]")
        ])
        safe_click(trigger)
        options = first_visible([(By.CSS_SELECTOR, "[role='option'], li[role='option']")])
        safe_click(options)


def get_terms_checkbox():
    # La checkbox peut être masquée (style custom) : on la cherche sans filtre de visibilité
    return wait.until(lambda d: d.find_element(By.CSS_SELECTOR, "input[type='checkbox']"))


def get_submit_button():
    return first_visible([
        (By.XPATH, "//button[contains(., 'Rejoindre Zavoka')]"),
        (By.XPATH, "//button[@type='submit']"),
    ])


def has_error_message() -> bool:
    els = driver.find_elements(
        By.CSS_SELECTOR,
        "[role='alert'], [class*='error' i], [class*='invalid' i], [class*='danger' i]",
    )
    return any(e.is_displayed() and e.text.strip() for e in els)


# ------------------------------------------------------------ remplissage
def get_create_account_button():
    """Bouton « Créer un compte » de la navbar de la page d'accueil (lien ou bouton)."""
    return first_visible([
        (By.XPATH, "//*[self::a or self::button]"
                   "[contains(normalize-space(.), 'Créer un compte')]"),
    ])


def open_signup():
    """Page d'accueil -> clic sur « Créer un compte » -> formulaire /signup."""
    driver.get(BASE_URL)
    safe_click(get_create_account_button())
    wait.until(lambda d: "/signup" in d.current_url)
    wait.until(lambda d: len(d.find_elements(By.CSS_SELECTOR, "input")) >= 5)


def fill_form(email, password, confirm, accept_terms=True):
    type_in(get_first_name(), FIRST_NAME)
    type_in(get_last_name(), LAST_NAME)
    choose_sex()
    type_in(get_profession(), PROFESSION)
    type_in(get_other(), OTHER)
    type_in(get_email(), email)
    pwd, pwd_confirm = get_passwords()[:2]
    type_in(pwd, password)
    type_in(pwd_confirm, confirm)
    if accept_terms:
        cb = get_terms_checkbox()
        if not cb.is_selected():
            safe_click(cb)


# ------------------------------------------------------------------ tests
def test_navigation_to_signup():
    """TC-00 : depuis l'accueil, le bouton « Créer un compte » mène à /signup."""
    driver.get(BASE_URL)
    assert "Zavoka" in driver.title or "Zavoka" in driver.page_source
    safe_click(get_create_account_button())
    wait.until(lambda d: "/signup" in d.current_url)
    assert "Créer votre compte" in driver.page_source


def test_page_elements():
    """TC-01 : tous les éléments du formulaire sont présents."""
    open_signup()
    assert "Créer votre compte" in driver.page_source
    for getter in (get_first_name, get_last_name, get_profession, get_other, get_email):
        assert getter().is_displayed()
    assert len(get_passwords()) == 2
    assert get_submit_button().is_displayed()


def test_submit_blocked_without_terms():
    """TC-02 : sans case CGU cochée, l'inscription ne doit pas aboutir."""
    open_signup()
    fill_form(unique_email(BASE_EMAIL), PASSWORD, PASSWORD, accept_terms=False)
    btn = get_submit_button()
    blocked = (not btn.is_enabled()) or btn.get_attribute("aria-disabled") == "true"
    if not blocked:
        safe_click(btn)
        time.sleep(2)
    assert blocked or "/signup" in driver.current_url


def test_password_mismatch():
    """TC-03 : mots de passe différents -> erreur, on reste sur /signup."""
    open_signup()
    fill_form(unique_email(BASE_EMAIL), PASSWORD, PASSWORD + "x")
    safe_click(get_submit_button())
    time.sleep(2)
    assert "/signup" in driver.current_url
    assert has_error_message()


def test_password_too_short():
    """TC-04 : mot de passe < 8 caractères -> refus."""
    open_signup()
    fill_form(unique_email(BASE_EMAIL), "abc123", "abc123")
    safe_click(get_submit_button())
    time.sleep(2)
    assert "/signup" in driver.current_url
    assert has_error_message()


def test_invalid_email():
    """TC-05 : email mal formé -> refus."""
    open_signup()
    fill_form("pas-un-email", PASSWORD, PASSWORD)
    safe_click(get_submit_button())
    time.sleep(2)
    assert "/signup" in driver.current_url


def test_signup_success():
    """TC-06 (nominal) : création du compte et accès à l'application."""
    open_signup()
    email = unique_email(BASE_EMAIL)
    fill_form(email, PASSWORD, PASSWORD)
    safe_click(get_submit_button())
    # Succès = on quitte /signup (redirection vers l'app ou page de vérification)
    wait.until(lambda d: "/signup" not in d.current_url)
    print(f"    Compte créé : {email} -> {driver.current_url}")


TESTS = [
    test_navigation_to_signup,
    test_page_elements,
    test_submit_blocked_without_terms,
    test_password_mismatch,
    test_password_too_short,
    test_invalid_email,
    test_signup_success,  # en dernier : il crée réellement un compte
]


def run_tests():
    results = []
    try:
        for test in TESTS:
            try:
                test()
                print(f"[PASS] {test.__name__}")
                results.append(True)
            except (AssertionError, TimeoutException) as exc:
                print(f"[FAIL] {test.__name__} : {exc}")
                driver.save_screenshot(f"debug_{test.__name__}.png")
                results.append(False)
        print(f"\nRésultat : {sum(results)}/{len(results)} tests réussis")
        input("Entrée pour fermer le navigateur...")
    except KeyboardInterrupt:
        print("\nArrêt demandé avec Ctrl + C.")
    finally:
        driver.quit()


if __name__ == "__main__":
    run_tests()
