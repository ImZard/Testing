from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Daftar test case
test_cases = [
    {"name": "1. Input Username valid", "username": " ", "password": "tes", "desc": "Input hanya username valid"},
    {"name": "2. Input Username tidak valid", "username": "tes", "password": "  ", "desc": "Input username tidak valid"},
    {"name": "3. Input Password valid", "username": "tes", "password": "  ", "desc": "Hanya password valid"},
    {"name": "4. Input Password tidak valid", "username": " ", "password": "dtstol", "desc": "Password salah"},
    {"name": "5. Input Username kosong", "username": "", "password": "  ", "desc": "Username kosong"},
    {"name": "6. Input Password kosong", "username": " ", "password": "", "desc": "Password kosong"},
    {"name": "7. Input Karakter teks unik", "username": "©!.-_&@%$", "password": "©!.-_&@%$", "desc": "hanya tes penulisan karakter unik"},
    {"name": "8. Login dengan inputan kosong", "username": "", "password": "", "expect_success": False},
    {"name": "9. Login hanya username diisi", "username": " ", "password": "", "expect_success": False},
    {"name": "10. Login hanya password diisi", "username": "", "password": "  ", "expect_success": False},
    {"name": "11. Login dengan username dan password valid(bisa username/password terlebih dahulu)", "username": " ", "password": "  ", "expect_success": True}
]

# Inisialisasi driver
driver = webdriver.Chrome()

def run_test(case):
    print(f"🔍 Testing: {case['name']} — {case.get('desc', '')}")

    # Buka halaman login
    driver.get("https://pbsi-score-system.firebaseapp.com/login")
    time.sleep(1)

    # Isi form login
    username_el = driver.find_element(By.ID, "ion-input-0")
    password_el = driver.find_element(By.ID, "ion-input-1")
    username_el.clear()
    password_el.clear()

    username_el.send_keys(case["username"])
    password_el.send_keys(case["password"])

    # Evaluasi test case
    # Evaluasi karakter unik di username & password (tanpa login)
    if case["name"] == "7. Input Karakter teks unik":
        entered_username = username_el.get_attribute("value")
        entered_password = password_el.get_attribute("value")
        if entered_username == "©!.-_&@%$" and entered_password == "©!.-_&@%$":
            print("✅ PASS: Karakter unik berhasil dimasukkan ke input.\n")
        else:
            print("❌ FAIL: Karakter unik tidak dimasukkan dengan benar.\n")
        return

    # Klik tombol login
    try:
        wait = WebDriverWait(driver, 10)
        login_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "login-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login_button)
        time.sleep(0.3)
        login_button.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", login_button)

    time.sleep(2)

    # Evaluasi berdasarkan URL
    success = driver.current_url == "https://pbsi-score-system.firebaseapp.com/admin-dashboard"

    # Bandingkan dengan ekspektasi
    if case.get("expect_success"):
        if success:
            print("✅ PASS: Login berhasil seperti yang diharapkan.\n")
        else:
            print("❌ FAIL: Login gagal, padahal seharusnya berhasil.\n")
    else:
        if not success:
            print("✅ PASS: Login gagal seperti yang diharapkan.\n")
        else:
            print("❌ FAIL: Login berhasil, padahal seharusnya gagal.\n")

# Jalankan semua test case
for tc in test_cases:
    run_test(tc)

# Tutup browser
driver.quit()