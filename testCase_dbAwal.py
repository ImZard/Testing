from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Inisialisasi driver
driver = webdriver.Chrome()

try:
    driver.get("https://pbsi-score-system.firebaseapp.com/login")
    time.sleep(1)

    username_input = driver.find_element(By.ID, "ion-input-0")
    password_input = driver.find_element(By.ID, "ion-input-1")
    username_input.send_keys("zard")
    password_input.send_keys("zrdtol")

    login_button = driver.find_element(By.CLASS_NAME, "login-button")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login_button)
    time.sleep(0.3)
    login_button.click()

    # Tunggu redirect login
    time.sleep(2)
    if "admin-dashboard" not in driver.current_url:
        print("❌ Login gagal\n")
        driver.quit()
        exit()
    print("✅ Login berhasil\n")


# -------------------------------------------------------------------------------------------
    # Test Case Klik tombol Pertandingan
    print("TEST CASE: Klik tombol Pertandingan dari dashboard awal ke dashboard match")
    try:
        wait = WebDriverWait(driver, 10)

        # Cari ion-item dengan routerlink /admin-match
        pertandingan_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//ion-item[@routerlink='/admin-match']"))
        )

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", pertandingan_button)
        pertandingan_button.click()
        time.sleep(2)

        if driver.current_url == "https://pbsi-score-system.firebaseapp.com/admin-match":
            print("✅ PASS: Berhasil membuka dashboard match.\n")
        else:
            print("❌ FAIL: Tidak berhasil membuka dashboard match.")
            print("URL sekarang:", driver.current_url, "\n")

    except Exception as e:
        print("❌ FAIL: Tombol Pertandingan tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")


    # === TEST CASE === Proteksi akses langsung tanpa login
    print("TEST CASE : Proteksi akses langsung tanpa login")
    driver.execute_script("window.open('https://pbsi-score-system.firebaseapp.com/admin-dashboard', '_blank');")
    driver.switch_to.window(driver.window_handles[1])

    # Hapus semua jejak login
    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear();")
    driver.execute_script("window.sessionStorage.clear();")
    driver.refresh()
    time.sleep(2)

    current_url = driver.current_url
    if current_url == "https://pbsi-score-system.firebaseapp.com/login":
        print("✅ PASS: Akses langsung tanpa login diarahkan ke halaman login.\n")
    else:
        print("❌ FAIL: Akses langsung tanpa login tidak diproteksi.\n")

    # Tutup tab kedua dan kembali ke tab utama
    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    time.sleep(1)

    # === TEST CASE === Akses langsung setelah login
    print("TEST CASE : Akses langsung setelah login")

    # Jalankan login ulang agar sesi baru aktif
    driver.get("https://pbsi-score-system.firebaseapp.com/login")
    time.sleep(1)

    username_input = driver.find_element(By.ID, "ion-input-0")
    password_input = driver.find_element(By.ID, "ion-input-1")
    username_input.send_keys("zard")
    password_input.send_keys("zrdtol")

    login_button = driver.find_element(By.CLASS_NAME, "login-button")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login_button)
    time.sleep(0.5)
    login_button.click()

    # Tunggu login berhasil
    time.sleep(2)
    if "admin-dashboard" not in driver.current_url:
        print("❌ FAIL: Login gagal sebelum TC Akses langsung.\n")
    else:
        # Simulasi akses langsung ke dashboard awal
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-dashboard")
        time.sleep(1)

        if driver.current_url == "https://pbsi-score-system.firebaseapp.com/admin-dashboard":
            print("✅ PASS: Akses langsung dashboard berhasil.\n")
        else:
            print("❌ FAIL: Tidak bisa tetap di dashboard admin.")
            print("URL sekarang:", driver.current_url, "\n")


finally:
    time.sleep(2)
    driver.quit()