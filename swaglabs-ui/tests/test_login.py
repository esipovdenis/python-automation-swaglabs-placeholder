# pytest -vv swaglabs-ui/tests
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

USERS = [
    ("standard_user", True,  "OK user"),
    ("locked_out_user", False, "Locked user"),
    ("problem_user", True,  "Images issues later"),
    ("performance_glitch_user", True, "May be slow"),
    ("error_user", True, "UI errors later"),
    ("visual_user", True, "Visual glitches later"),
]

PASSWORD = "secret_sauce"

@pytest.mark.parametrize("username, expect_success, _", USERS)
def test_login_variants(driver, base_url, username, expect_success, _):
    driver.get(base_url)

    user = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "user-name"))
    )
    pwd = driver.find_element(By.ID, "password")

    user.clear(); user.send_keys(username)
    pwd.clear();  pwd.send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    if expect_success:
        WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
        assert "inventory.html" in driver.current_url
        # вернёмся на логин для следующей параметризации
        driver.get(base_url)
    else:
        err = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
        assert "locked out" in err.text.lower()
