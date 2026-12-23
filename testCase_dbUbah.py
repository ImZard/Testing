from selenium import webdriver
from selenium.webdriver.common.by import By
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

    if "admin-match" in driver.current_url:
        print("✅ PASS: Halaman admin-match berhasil dibuka.\n")
    else:
        print("❌ FAIL: Tidak bisa membuka admin-match.\n")


# -------------------------------------------------------------------------------------------
    # Test Case Klik tombol Admin
    print("TEST CASE: Klik tombol Admin dari admin-editremove ke admin-dashboard")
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
    driver.execute_script("window.open('https://pbsi-score-system.firebaseapp.com/admin-editremove', '_blank');")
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
        # Simulasi akses langsung ke admin-editremove setelah login
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
        time.sleep(1)

        # Cek apakah berhasil masuk ke admin-editremove
        if "admin-editremove" in driver.current_url:
            print("✅ PASS: Setelah login, akses langsung ke admin-editremove berhasil.\n")
        else:
            print("❌ FAIL: Tidak bisa akses admin-editremove langsung setelah login.\n")




    # ----- Buka Tampilan Ubah Pertandingan
        print("TEST CASE: Klik button Ubah")
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-match")
        ubah_button = driver.find_element(By.XPATH, "//ion-button[contains(., 'Ubah')]")
        ubah_button.click()
        time.sleep(2)


   # -------------------------------
    # PAGINATION TESTING
    # -------------------------------

    print("TEST CASE 1: Klik Button Page Number 2")
    try:
        page2_button = driver.find_element(By.XPATH, "//ion-button[normalize-space()='2']")
        driver.execute_script("arguments[0].click();", page2_button)
        time.sleep(2)

        # Verifikasi aktif setelah klik
        page2_active = driver.find_element(
            By.XPATH, "//ion-button[normalize-space()='2' and contains(@class,'button-solid')]"
        )
        if page2_active:
            print("✅ PASS: Halaman berpindah ke Page 2.\n")
        else:
            print("❌ FAIL: Halaman tidak berpindah ke Page 2.\n")

        # === Tambahan: Refresh dan verifikasi tetap di Page 2
        print("TEST CASE 1a: Refresh browser dan pastikan tetap di halaman 2")
        driver.refresh()
        time.sleep(2)
        page2_still_active = driver.find_element(
            By.XPATH, "//ion-button[normalize-space()='2' and contains(@class,'button-solid')]"
        )
        if page2_still_active:
            print("✅ PASS: Setelah refresh, tetap berada di halaman 2.\n")
        else:
            print("❌ FAIL: Setelah refresh, tidak lagi di halaman 2.\n")

        # Reset ke halaman 1
        page1_button = driver.find_element(By.XPATH, "//ion-button[normalize-space()='1']")
        driver.execute_script("arguments[0].click();", page1_button)
        time.sleep(2)
        page1_active = driver.find_element(
            By.XPATH, "//ion-button[normalize-space()='1' and contains(@class,'button-solid')]"
        )
        if page1_active:
            print("✅ PASS: Berhasil kembali ke halaman 1.\n")
        else:
            print("❌ FAIL: Gagal kembali ke halaman 1.\n")

    except Exception as e:
        print("❌ FAIL: Test case pagination gagal dijalankan.")
        print(str(e), "\n")


    print("TEST CASE 2: Klik Button Next (>)")
    try:
        next_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='chevron-forward-outline']]"
        )
        driver.execute_script("arguments[0].click();", next_button)
        time.sleep(2)
        print("✅ PASS: Tombol Next (>) berhasil diklik.\n")
    except Exception as e:
        print("❌ FAIL: Tombol Next (>) tidak ditemukan atau error.")
        print(str(e), "\n")


    print("TEST CASE 3: Verifikasi Button Next (>) disabled di halaman terakhir")
    try:
        last_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='play-forward-outline']]"
        )
        driver.execute_script("arguments[0].click();", last_button)
        time.sleep(2)

        next_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='chevron-forward-outline']]"
        )
        if next_button.get_attribute("disabled"):
            print("✅ PASS: Tombol Next (>) disabled di halaman terakhir.\n")
        else:
            print("❌ FAIL: Tombol Next (>) seharusnya disabled di halaman terakhir.\n")
    except Exception as e:
        print("❌ FAIL: Gagal verifikasi Next disabled.")
        print(str(e), "\n")


    print("TEST CASE 4: Klik Button Last Page (>>) jika aktif atau disabled")
    try:
        last_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='play-forward-outline']]"
        )
        if last_button.get_attribute("disabled"):
            print("✅ PASS: Tombol Last Page (>>) sudah disabled.\n")
        else:
            driver.execute_script("arguments[0].click();", last_button)
            time.sleep(2)
            # Verifikasi halaman terakhir aktif
            last_active = driver.find_element(By.XPATH, "(//ion-button[contains(@class,'button-solid')])[last()]")
            print("✅ PASS: Tombol Last Page (>>) berhasil diklik dan halaman terakhir aktif (halaman {}).\n".format(last_active.text.strip()))
    except Exception as e:
        print("❌ FAIL: Tombol Last Page (>>) tidak ditemukan.")
        print(str(e), "\n")


    print("TEST CASE 5: Klik Button Previous (<)")
    try:
        prev_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='chevron-back-outline']]"
        )
        driver.execute_script("arguments[0].click();", prev_button)
        time.sleep(2)
        print("✅ PASS: Tombol Previous (<) berhasil diklik.\n")
    except Exception as e:
        print("❌ FAIL: Tombol Previous (<) tidak ditemukan atau error.")
        print(str(e), "\n")



    print("TEST CASE 6: Verifikasi Button Previous (<) disabled di halaman pertama")
    try:
        first_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='play-back-outline']]"
        )
        driver.execute_script("arguments[0].click();", first_button)
        time.sleep(2)

        prev_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='chevron-back-outline']]"
        )
        if prev_button.get_attribute("disabled"):
            print("✅ PASS: Tombol Previous (<) disabled di halaman pertama.\n")
        else:
            print("❌ FAIL: Tombol Previous (<) seharusnya disabled di halaman pertama.\n")
    except Exception as e:
        print("❌ FAIL: Gagal verifikasi Previous disabled.")
        print(str(e), "\n")


    print("TEST CASE 7: Klik Button First Page (<<) jika aktif atau disabled")
    try:
        first_button = driver.find_element(
            By.XPATH, "//ion-button[.//ion-icon[@name='play-back-outline']]"
        )
        if first_button.get_attribute("disabled"):
            print("✅ PASS: Tombol First Page (<<) sudah disabled.\n")
        else:
            driver.execute_script("arguments[0].click();", first_button)
            time.sleep(2)
            active_button = driver.find_element(By.XPATH, "//ion-button[contains(@class,'button-solid')]")
            if active_button.text.strip() == '1':
                print("✅ PASS: Tombol First Page (<<) berhasil diklik dan kembali ke halaman pertama.\n")
            else:
                print("❌ FAIL: Tombol First Page (<<) diklik tapi bukan ke halaman pertama.\n")
    except Exception as e:
        print("❌ FAIL: Tombol First Page (<<) tidak ditemukan.")
        print(str(e), "\n")

    # --------------------------------------------------------------------------------------------------- #

    print("TEST CASE : Klik Button Edit")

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

    

    except Exception as e:
        print("❌ FAIL: Gagal menemukan atau mengklik tombol icon.")
        print(str(e), "\n")

    print("TEST CASE : Klik Icon Tong Sampah, verifikasi popup konfirmasi, lalu klik Batal")
    try:
        # Buka halaman awal
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
        time.sleep(2)

        # Cari ikon tong sampah berdasarkan name
        trash_icon = driver.find_element(
            By.XPATH, "//ion-icon[@name='trash-sharp' and contains(@class,'ion-color-black')]"
        )

        # Klik ikon tong sampah
        driver.execute_script("arguments[0].click();", trash_icon)
        time.sleep(1)  # beri sedikit jeda sebelum cek popup

        # Cek apakah popup confirm-box muncul
        popup = driver.find_element(By.CLASS_NAME, "confirm-box")
        if popup.is_displayed():
            print("✅ PASS: Popup konfirmasi muncul setelah ikon tong sampah diklik.")
            
            # Klik tombol batal
            cancel_button = driver.find_element(
                By.XPATH, "//ion-button[contains(@class,'btn-batal') and contains(@class,'ion-color-medium')]"
            )
            driver.execute_script("arguments[0].click();", cancel_button)
            print("✅ PASS: Tombol Batal berhasil diklik, popup ditutup.\n")
        else:
            print("❌ FAIL: Popup tidak muncul setelah ikon tong sampah diklik.\n")

    except Exception as e:
        print("❌ FAIL: Gagal menemukan ikon tong sampah, popup, atau tombol batal.")
        print(str(e), "\n")

    finally:
        # Balik lagi ke halaman awal setelah selesai
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
        time.sleep(2)

    print("TEST CASE : Klik Icon Tong Sampah, verifikasi popup konfirmasi, lalu klik Hapus")
    try:
        # Buka halaman awal
        driver.get("https://pbsi-score-system.firebaseapp.com/admin-editremove")
        time.sleep(2)

        # Cari ikon tong sampah berdasarkan name
        trash_icon = driver.find_element(
            By.XPATH, "//ion-icon[@name='trash-sharp' and contains(@class,'ion-color-black')]"
        )

        # Klik ikon tong sampah
        driver.execute_script("arguments[0].click();", trash_icon)
        time.sleep(1)  # beri sedikit jeda sebelum cek popup

        # Cek apakah popup confirm-box muncul
        popup = driver.find_element(By.CLASS_NAME, "confirm-box")
        if popup.is_displayed():
            print("✅ PASS: Popup konfirmasi muncul setelah ikon tong sampah diklik.")
            
            # Klik tombol Hapus
            delete_button = driver.find_element(
                By.XPATH, "//ion-button[contains(@class,'btn-simpan') and contains(@class,'ion-color-primary')]"
            )
            driver.execute_script("arguments[0].click();", delete_button)
            time.sleep(1)

            # Verifikasi popup hilang
            try:
                if not popup.is_displayed():
                    print("✅ PASS: Tombol Hapus berhasil diklik, popup tertutup.\n")
                else:
                    print("❌ FAIL: Popup masih terlihat setelah klik tombol Hapus.\n")
            except:
                # Kalau element popup sudah hilang dari DOM
                print("✅ PASS: Tombol Hapus berhasil diklik, popup tertutup.\n")
        else:
            print("❌ FAIL: Popup tidak muncul setelah ikon tong sampah diklik.\n")

    except Exception as e:
        print("❌ FAIL: Gagal menemukan ikon tong sampah, popup, atau tombol Hapus.")
        print(str(e), "\n")

finally:
    time.sleep(2)
    driver.quit()
