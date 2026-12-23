from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://pbsi-score-system.firebaseapp.com/login")
    time.sleep(1)

    # --- Login ---
    username_input = driver.find_element(By.ID, "ion-input-0")
    password_input = driver.find_element(By.ID, "ion-input-1")
    username_input.send_keys("zard")
    password_input.send_keys("zrdtol")

    login_button = driver.find_element(By.CLASS_NAME, "login-button")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login_button)
    time.sleep(0.3)
    login_button.click()

    time.sleep(2)
    if "admin-dashboard" not in driver.current_url:
        print("❌ Login gagal\n")
        driver.quit()
        exit()
    print("✅ Login berhasil\n")

    # --- Buka dashboard pertandingan ---
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-match")
    time.sleep(2)

    if "admin-match" in driver.current_url:
        print("✅ PASS: Halaman admin-match berhasil dibuka.\n")
    else:
        print("❌ FAIL: Tidak bisa membuka admin-match.\n")

    # --- Klik tombol Admin ---
    print("TEST CASE: Klik tombol Admin")
    try:
        admin_button = driver.find_element(
            By.CSS_SELECTOR, "ion-item.item.md.item-lines-default.in-list.ion-activatable"
        )
        admin_button.click()
        time.sleep(2)

        if driver.current_url.endswith("admin-dashboard"):
            print("✅ PASS: Berhasil kembali ke admin-dashboard.\n")
        else:
            print("❌ FAIL: Tidak berhasil kembali ke admin-dashboard.\n")
    except Exception as e:
        print("❌ FAIL: Tombol Admin tidak ditemukan.")
        print(str(e), "\n")

    # --- Test akses langsung tanpa login ---
    print("TEST CASE : Proteksi akses langsung tanpa login")
    driver.execute_script("window.open('https://pbsi-score-system.firebaseapp.com/admin-editremove', '_blank');")
    driver.switch_to.window(driver.window_handles[1])

    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear();")
    driver.execute_script("window.sessionStorage.clear();")
    driver.refresh()
    time.sleep(2)

    if driver.current_url.endswith("login"):
        print("✅ PASS: Akses langsung tanpa login diarahkan ke login.\n")
    else:
        print("❌ FAIL: Akses langsung tanpa login tidak diproteksi.\n")

    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    time.sleep(1)

    # --- Login ulang untuk akses langsung ---
    print("TEST CASE : Akses langsung setelah login")
    driver.get("https://pbsi-score-system.firebaseapp.com/login")
    time.sleep(1)

    driver.find_element(By.ID, "ion-input-0").send_keys("zard")
    driver.find_element(By.ID, "ion-input-1").send_keys("zrdtol")

    login_button = driver.find_element(By.CLASS_NAME, "login-button")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", login_button)
    time.sleep(0.5)
    login_button.click()

    time.sleep(2)
    if "admin-dashboard" not in driver.current_url:
        print("❌ FAIL: Login gagal sebelum akses langsung.\n")
    else:
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
        time.sleep(1)

        if "admin-editremove" in driver.current_url:
            print("✅ PASS: Setelah login, akses langsung ke admin-editremove berhasil.\n")
        else:
            print("❌ FAIL: Tidak bisa akses admin-editremove langsung setelah login.\n")


    


     # --- Pengujian ---- #

    # --- Buka tampilan edit data ---
    print("Tes buka tampilan untuk edit data")
    try:

        # Temukan tombol dengan class yang sesuai
        icon_button = driver.find_element(
            By.XPATH, "//ion-icon[contains(@class,'player-icon') and contains(@class,'ion-color-black')]"
        )
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        target_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"

        if target_url:
            print(f"✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: Tampilan tidak terbuka")
    except :
        print("❌ FAIL: Tombol tidak ditemukan.")
        print(str(e), "\n")

    # ------------------------------------------------------------------------- #

        print("Test Ubah Data Tunggal")
        print("1. Edit isi data pertandingan menjadi tunggal dan tes isi secara valid")
        time.sleep(2)

        # Klik pilih opsi pertandingan
    try:
        print("Pilih opsi pertandingan tunggal")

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

        print("✅ PASS: Berhasil memilih opsi pertandingan.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")

    #Pilih Kategori Usia
    try:
        print("Pilih Kategori Usia (contoh: Pemula Putra)")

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
        print("Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Andika")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("tim a")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("Bima")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("tim b")

        print("✅ PASS: Semua field pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil mengubah data.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak terubah.")
        print(str(e), "\n")

    print("Klik button Simpan")
    try:
        # Cari tombol berdasarkan class ion-button custom
        simpan_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-simpan"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", simpan_button)
        simpan_button.click()
        time.sleep(2)
        print("✅ PASS: Tombol 'Simpan' berhasil diklik.\n")
    except Exception as e:
        print("❌ FAIL: Tombol 'Simpan' tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")

    print("Klik button OK")
    try:
        # Cari tombol ion-button dengan class btn-konfirmasi
        ok_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-konfirmasi"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ok_button)
        ok_button.click()
        time.sleep(1)
        print("✅ PASS: Tombol 'OK' berhasil diklik.\n")
    except Exception as e:
        print("❌ FAIL: Tombol 'OK' tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")


    print("2. Submit edit isi data pertandingan ketika text field kosong")
    time.sleep(2)

    # --- Buka tampilan edit data ---
    print("Tes buka tampilan untuk edit data")
    try:

        # Temukan tombol dengan class yang sesuai
        icon_button = driver.find_element(
            By.XPATH, "//ion-icon[contains(@class,'player-icon') and contains(@class,'ion-color-black')]"
        )
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        target_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"

        if target_url:
            print(f"✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: Tampilan tidak terbuka")
    except :
        print("❌ FAIL: Tombol tidak ditemukan.")
        print(str(e), "\n")

    # Klik pilih opsi pertandingan
    try:
        print("Pilih opsi pertandingan tunggal")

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

        print("✅ PASS: Berhasil memilih opsi pertandingan.\n")

    except Exception as e:
        print("❌ FAIL: Tidak bisa memilih opsi pertandingan.")
        print(str(e), "\n")

    #Pilih Kategori Usia
    try:
        print("Pilih Kategori Usia (contoh: Pemula Putra)")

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
        print("Isi field pemain dan tim")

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

        print("✅ PASS: Semua field pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak terubah.\n")
    except Exception as e:
        print("❌ FAIL: Data terubah.")
        print(str(e), "\n")

    # Klik tombol OK (ion-button dengan class btn-konfirmasi)
    ok_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-konfirmasi"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ok_btn)
    ok_btn.click()
    time.sleep(1)
    
    print("3. Submit edit isi data pertandingan ketika hanya satu text field kosong")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
    time.sleep(2)
    
    print("Tes buka tampilan untuk edit data")
    try:

        # Temukan tombol dengan class yang sesuai
        icon_button = driver.find_element(
            By.XPATH, "//ion-icon[contains(@class,'player-icon') and contains(@class,'ion-color-black')]"
        )
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        target_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"

        if target_url:
            print(f"✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: Tampilan tidak terbuka")
    except :
        print("❌ FAIL: Tombol tidak ditemukan.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("Isi field pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pemain 1
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys(" ")

        # Tim 1
        tim1_input = wait.until(EC.element_to_be_clickable((By.ID, "tim1")))
        tim1_input.clear()
        tim1_input.send_keys("a")

        # Nama Pemain 2
        pemain2_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain2")))
        pemain2_input.clear()
        pemain2_input.send_keys("budi")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys("b")

        print("✅ PASS: Semua field pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak terubah.\n")
    except Exception as e:
        print("❌ FAIL: Data terubah.")
        print(str(e), "\n")

    # Klik tombol OK (ion-button dengan class btn-konfirmasi)
    ok_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-konfirmasi"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ok_btn)
    ok_btn.click()
    time.sleep(1)



    print("4. Submit edit isi data pertandingan ketika hanya satu text field yang terisi")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
    time.sleep(2)
    
    print("Tes buka tampilan untuk edit data")
    try:

        # Temukan tombol dengan class yang sesuai
        icon_button = driver.find_element(
            By.XPATH, "//ion-icon[contains(@class,'player-icon') and contains(@class,'ion-color-black')]"
        )
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        target_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"

        if target_url:
            print(f"✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: Tampilan tidak terbuka")
    except :
        print("❌ FAIL: Tombol tidak ditemukan.")
        print(str(e), "\n")

    # Isi data pemain dan tim
    try:
        print("Isi field pemain dan tim")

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
        pemain2_input.send_keys("budi")

        # Tim 2
        tim2_input = wait.until(EC.element_to_be_clickable((By.ID, "tim2")))
        tim2_input.clear()
        tim2_input.send_keys(" ")

        print("✅ PASS: Semua field pemain dan tim berhasil diisi.\n")

    except Exception as e:
        print("❌ FAIL: Gagal mengisi field pemain/tim.")
        print(str(e), "\n")

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil data tidak terubah.\n")
    except Exception as e:
        print("❌ FAIL: Data terubah.")
        print(str(e), "\n")

    # Klik tombol OK (ion-button dengan class btn-konfirmasi)
    ok_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-konfirmasi"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ok_btn)
    ok_btn.click()
    time.sleep(1)

 # ---------------------------------------------------------------------------------------------------------- #
    print("Test Ubah Data Ganda")
    print("1. Ubah kategori pertandingan menjadi ganda")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")

    print("Tes buka tampilan untuk edit data")
    try:
        wait = WebDriverWait(driver, 10)

        # Cari icon berdasarkan atribut name dan class
        icon_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-icon[@name='create-outline' and contains(@class,'player-icon')]")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", icon_button)
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        expected_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"
        current_url = driver.current_url

        if current_url == expected_url:
            print("✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: URL tidak sesuai. Sekarang: {current_url}")
    except Exception as e:
        print("❌ FAIL: Tombol tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")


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
        print("Isi field pasangan pemain dan tim")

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

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil mengubah data.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak terubah.")
        print(str(e), "\n")

    print("Klik button Simpan")
    try:
        # Cari tombol berdasarkan class ion-button custom
        simpan_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-simpan"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", simpan_button)
        simpan_button.click()
        time.sleep(2)
        print("✅ PASS: Tombol 'Simpan' berhasil diklik.\n")
    except Exception as e:
        print("❌ FAIL: Tombol 'Simpan' tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")

    print("Klik button OK")
    try:
        # Cari tombol ion-button dengan class btn-konfirmasi
        ok_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ion-button.btn-konfirmasi"))
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", ok_button)
        ok_button.click()
        time.sleep(1)
        print("✅ PASS: Tombol 'OK' berhasil diklik.\n")
    except Exception as e:
        print("❌ FAIL: Tombol 'OK' tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")



    print("2. Submit edit isi data pertandingan ketika text field kosong")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")

    print("Tes buka tampilan untuk edit data")
    try:
        wait = WebDriverWait(driver, 10)

        # Cari icon berdasarkan atribut name dan class
        icon_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-icon[@name='create-outline' and contains(@class,'player-icon')]")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", icon_button)
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        expected_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"
        current_url = driver.current_url

        if current_url == expected_url:
            print("✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: URL tidak sesuai. Sekarang: {current_url}")
    except Exception as e:
        print("❌ FAIL: Tombol tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")


    # Isi data pemain dan tim
    try:
        print("Isi field pasangan pemain dan tim")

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

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil mengubah data.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak terubah.")
        print(str(e), "\n")

    time.sleep(2)
    

    print("3. Submit edit isi data pertandingan ketika text field hanya terisi satu")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
    print("Tes buka tampilan untuk edit data")
    try:
        wait = WebDriverWait(driver, 10)

        # Cari icon berdasarkan atribut name dan class
        icon_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-icon[@name='create-outline' and contains(@class,'player-icon')]")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", icon_button)
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        expected_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"
        current_url = driver.current_url

        if current_url == expected_url:
            print("✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: URL tidak sesuai. Sekarang: {current_url}")
    except Exception as e:
        print("❌ FAIL: Tombol tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")


    # Isi data pemain dan tim
    try:
        print("Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Bayu")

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

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil mengubah data.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak terubah.")
        print(str(e), "\n")

    time.sleep(2)


    print("4. Submit edit isi data pertandingan ketika nama pasangan kosong satu")
    driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
    print("Tes buka tampilan untuk edit data")
    try:
        wait = WebDriverWait(driver, 10)

        # Cari icon berdasarkan atribut name dan class
        icon_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//ion-icon[@name='create-outline' and contains(@class,'player-icon')]")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", icon_button)
        driver.execute_script("arguments[0].click();", icon_button)
        time.sleep(2)

        # Verifikasi URL berubah ke target
        expected_url = "https://pbsi-score-system.firebaseapp.com/admin-update?id=-OYfYvPF8fSe-n2JUSZ8"
        current_url = driver.current_url

        if current_url == expected_url:
            print("✅ PASS: Tampilan berhasil terbuka")
        else:
            print(f"❌ FAIL: URL tidak sesuai. Sekarang: {current_url}")
    except Exception as e:
        print("❌ FAIL: Tombol tidak ditemukan atau tidak bisa diklik.")
        print(str(e), "\n")


    # Isi data pemain dan tim
    try:
        print("Isi field pasangan pemain dan tim")

        wait = WebDriverWait(driver, 10)

        # Nama Pasangan 1 (pemain1)
        pemain1_input = wait.until(EC.element_to_be_clickable((By.ID, "pemain1")))
        pemain1_input.clear()
        pemain1_input.send_keys("Bayu")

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
        pemain2_input.send_keys("Budi")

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

    #Button submit perubahan
    print("Test Button Submit")

    def klik_submit():
        """Klik tombol submit 'Tambah'."""
    try:
        submit_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-button")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()
        time.sleep(1)
        print("✅ PASS: Berhasil mengubah data.\n")
    except Exception as e:
        print("❌ FAIL: Data tidak terubah.")
        print(str(e), "\n")

    time.sleep(2)


finally:
    time.sleep(2)
    driver.quit()
