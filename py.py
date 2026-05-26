
username_db = ""
password_db = ""

while True:
    print("\n=== MENU ===")
    print("1. Register")
    print("2. Login")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    
    if pilihan == "1":
        username = input("Buat username: ")
        password = input("Buat password: ")

        username_db = username
        password_db = password

        print("Register berhasil!")

    
    elif pilihan == "2":
        username = input("Masukkan username: ")
        password = input("Masukkan password: ")

        if username == username_db and password == password_db:
            print("Login berhasil!")
        
        elif username != username_db:
            print("Username salah!")

        elif password != password_db:
            print("Password salah!")

        else:
            print("Login gagal!")

    
    elif pilihan == "3":
        print("Program selesai.")
        break

    
    else:
        print("Pilihan tidak tersedia!")