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

    # Buka halaman dashboard pertandingan
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-match")
    time.sleep(2)


# -------------------------------------------------------------------------------------------
    # Test Case Klik tombol Admin
    print("TEST CASE: Klik tombol Admin dari admin-match ke admin-dashboard")
    try:
        admin_button = driver.find_element(By.CLASS_NAME, 
            "item.md.item-lines-default.in-list.ion-activatable.ion-focusable.hydrated")
        admin_button.click()
        time.sleep(2)

        if driver.current_url == "https://pbsi-score-system.firebaseapp.com/admin-dashboard":
            print("✅ PASS: Berhasil kembali ke admin-dashboard.\n")
        else:
            print("❌ FAIL: Tidak berhasil kembali ke admin-dashboard.\n")
    except Exception as e:
        print("❌ FAIL: Tombol Admin tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")

    # === TEST CASE === Proteksi akses langsung tanpa login
    print("TEST CASE : Proteksi akses langsung tanpa login")
    driver.execute_script("window.open('https://pbsi-score-system.firebaseapp.com/admin-addmatch', '_blank');")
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
        print("❌ FAIL: Login gagal sebelum TC2b.\n")
    else:
    # Simulasi akses langsung ke admin-addmatch setelah login
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")
    time.sleep(1)

# Cek apakah berhasil masuk ke admin-addmatch
    if "admin-match" in driver.current_url:
        print("✅ PASS: Setelah login, akses langsung ke admin-addmatch berhasil.\n")
    else:
        print("❌ FAIL: Tidak bisa akses admin-addmatch langsung setelah login.\n")

    
    # --------------------------------------------------------------------------- #
    print("Tes Tambah Data Pertandingan Tunggal")
    print("1. Tes Valid Tambah Data Tunggal")
    # Klik pilih opsi pertandingan
    try:
        print("TEST CASE: Pilih opsi pertandingan tunggal")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu opsi muncul
        option_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "select-interface-option"))
        )
        option_element.click()
        time.sleep(1)


    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")

    #Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Budi")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("A")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Andi")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("B")


    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil menambah data tunggal.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("2. Test text field kosong")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")
    # Klik pilih opsi pertandingan
    try:
        print("TEST CASE: Pilih opsi pertandingan tunggal")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu opsi muncul
        option_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "select-interface-option"))
        )
        option_element.click()
        time.sleep(1)


    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")

    #Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys(" ")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys(" ")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys(" ")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys(" ")


    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak tertambah.\n")
    except Exception as e:
        print("❌ FAIL: Data tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("3. Test ketika hanya salah satu field kosong")#contoh pemain 2 kosong
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")
    # Klik pilih opsi pertandingan
    try:
        print("TEST CASE: Pilih opsi pertandingan tunggal")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu opsi muncul
        option_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "select-interface-option"))
        )
        option_element.click()
        time.sleep(1)


    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")

    #Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Andi")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("a")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys(" ")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("b")


    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak tertambah.\n")
    except Exception as e:
        print("❌ FAIL: Data tertambah.")
        print(str(e), "\n")

    print("4. Test ketika hanya salah satu field terisi")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")
    # Klik pilih opsi pertandingan
    try:
        print("TEST CASE: Pilih opsi pertandingan tunggal")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu opsi muncul
        option_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "select-interface-option"))
        )
        option_element.click()
        time.sleep(1)


    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")

    #Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Andi")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys(" ")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys(" ")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys(" ")


    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak tertambah.\n")
    except Exception as e:
        print("❌ FAIL: Data tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("5. Test tambah tanpa memilih kategori pertandingan")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")

    #Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Andi")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("a")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Budi")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("b")


    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak tertambah.\n")
    except Exception as e:
        print("❌ FAIL: Data tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("6. Test tambah ketika kategori usia tidak dipilih")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")
    # Klik pilih opsi pertandingan
    try:
        print("TEST CASE: Pilih opsi pertandingan tunggal")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu opsi muncul
        option_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "select-interface-option"))
        )
        option_element.click()
        time.sleep(1)


    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")


    # Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Andi")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("a")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Budi")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("b")


    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak tertambah.\n")
    except Exception as e:
        print("❌ FAIL: Data tertambah.")
        print(str(e), "\n")

    time.sleep(4)


# -------------------------------------------------------------------------------------------------#

    print("Test Tambah Data Ganda")
    print("1. Tambah data valid")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")
    # Klik pilih opsi pertandingan "Ganda"
    try:
        print("TEST CASE: Pilih opsi pertandingan Ganda")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu dan klik opsi dengan teks "Ganda"
        ganda_option = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//ion-radio[contains(text(), 'Ganda')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ganda_option)
        ganda_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih opsi pertandingan Ganda.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan Ganda.")
        print(str(e), "\n")

#Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

# Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Budi")

        # Pasangan Pemain 1 (pemain1_partner)
        pemain1_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1_partner")))
        pemain1_partner_input.clear()
        pemain1_partner_input.send_keys("Cahyo")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("A")

        # Nama Pasangan 2 (pemain2)
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Andi")

        # Pasangan Pemain 2 (pemain2_partner)
        pemain2_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2_partner")))
        pemain2_partner_input.clear()
        pemain2_partner_input.send_keys("Dimas")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("B")

        print("✅ PASS: Semua field pasangan pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pasangan pemain/tim.")
        print(str(e), "\n")

#Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil menambah data ganda.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("2. Tambah data ketika text field kosong")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")

    #Klik pilih opsi pertandingan "Ganda"
    try:
        print("TEST CASE: Pilih opsi pertandingan Ganda")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu dan klik opsi dengan teks "Ganda"
        ganda_option = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//ion-radio[contains(text(), 'Ganda')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ganda_option)
        ganda_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih opsi pertandingan Ganda.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan Ganda.")
        print(str(e), "\n")

#Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

# Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys(" ")

        # Pasangan Pemain 1 (pemain1_partner)
        pemain1_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1_partner")))
        pemain1_partner_input.clear()
        pemain1_partner_input.send_keys(" ")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys(" ")

        # Nama Pasangan 2 (pemain2)
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys(" ")

        # Pasangan Pemain 2 (pemain2_partner)
        pemain2_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2_partner")))
        pemain2_partner_input.clear()
        pemain2_partner_input.send_keys(" ")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys(" ")

        print("✅ PASS: Semua field pasangan pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pasangan pemain/tim.")
        print(str(e), "\n")

#Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil menambah data ganda.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("3. Tambah data ketika salah satu text field kosong")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")

     #Klik pilih opsi pertandingan "Ganda"
    try:
        print("TEST CASE: Pilih opsi pertandingan Ganda")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu dan klik opsi dengan teks "Ganda"
        ganda_option = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//ion-radio[contains(text(), 'Ganda')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ganda_option)
        ganda_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih opsi pertandingan Ganda.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan Ganda.")
        print(str(e), "\n")

#Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

# Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Budi")

        # Pasangan Pemain 1 (pemain1_partner)
        pemain1_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1_partner")))
        pemain1_partner_input.clear()
        pemain1_partner_input.send_keys(" ")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("A")

        # Nama Pasangan 2 (pemain2)
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Andi")

        # Pasangan Pemain 2 (pemain2_partner)
        pemain2_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2_partner")))
        pemain2_partner_input.clear()
        pemain2_partner_input.send_keys("Dimas")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("B")

        print("✅ PASS: Semua field pasangan pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pasangan pemain/tim.")
        print(str(e), "\n")

#Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil menambah data ganda.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("4. Menambah data ketika hanya salah satu text field yang terisi")#contoh hanya nama pemain 1 di pasangan 1
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")

     #Klik pilih opsi pertandingan "Ganda"
    try:
        print("TEST CASE: Pilih opsi pertandingan Ganda")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu dan klik opsi dengan teks "Ganda"
        ganda_option = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//ion-radio[contains(text(), 'Ganda')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ganda_option)
        ganda_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih opsi pertandingan Ganda.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan Ganda.")
        print(str(e), "\n")

#Pilih Kategori Usia
    try:
        print("TEST CASE: Pilih Kategori Usia (contoh: Pemula Putra)")

        wait = WebDriverWait(driver, 10)

        # Klik ion-select berdasarkan placeholder
        usia_select = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-select[@placeholder='Pilih Kategori Usia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usia_select)
        usia_select.click()
        time.sleep(1)

        # Klik opsi Pemula Putra di popover
        pemula_putra_option = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-radio[contains(text(), 'Pemula Putra')]")
            )
        )
        pemula_putra_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih kategori usia Pemula Putra.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih kategori usia Pemula Putra.")
        print(str(e), "\n")

# Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Budi")

        # Pasangan Pemain 1 (pemain1_partner)
        pemain1_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1_partner")))
        pemain1_partner_input.clear()
        pemain1_partner_input.send_keys(" ")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys(" ")

        # Nama Pasangan 2 (pemain2)
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys(" ")

        # Pasangan Pemain 2 (pemain2_partner)
        pemain2_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2_partner")))
        pemain2_partner_input.clear()
        pemain2_partner_input.send_keys(" ")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys(" ")

        print("✅ PASS: Semua field pasangan pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pasangan pemain/tim.")
        print(str(e), "\n")

#Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil menambah data ganda.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak tertambah.")
        print(str(e), "\n")

    time.sleep(4)

    print("5. Menambah data ketika kategori usia tidak dipilih")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-addmatch")

     #Klik pilih opsi pertandingan "Ganda"
    try:
        print("TEST CASE: Pilih opsi pertandingan Ganda")

        wait = WebDriverWait(driver, 10)

        # Tunggu ion-select terlihat
        select_element = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "custom-select"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        select_element.click()
        time.sleep(1)

        # Tunggu dan klik opsi dengan teks "Ganda"
        ganda_option = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//ion-radio[contains(text(), 'Ganda')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ganda_option)
        ganda_option.click()
        time.sleep(1)

        print("✅ PASS: Berhasil memilih opsi pertandingan Ganda.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan Ganda.")
        print(str(e), "\n")


# Isi data pemain dan tim
    try:
        print("TEST CASE: Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Budi")

        # Pasangan Pemain 1 (pemain1_partner)
        pemain1_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1_partner")))
        pemain1_partner_input.clear()
        pemain1_partner_input.send_keys("Cahyo")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("A")

        # Nama Pasangan 2 (pemain2)
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Andi")

        # Pasangan Pemain 2 (pemain2_partner)
        pemain2_partner_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2_partner")))
        pemain2_partner_input.clear()
        pemain2_partner_input.send_keys("Dimas")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("B")

        print("✅ PASS: Semua field pasangan pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pasangan pemain/tim.")
        print(str(e), "\n")

#Button tambah data
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil menambah data ganda.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak tertambah.")
        print(str(e), "\n")

    time.sleep(4)

finally:
    time.sleep(2)
    driver.quit()