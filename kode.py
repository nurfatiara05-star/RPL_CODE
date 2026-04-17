def proses(u, p, n):
    if u == "admin" and p == "123":
        login = True
    else:
        login = False

    if n > 60:
        lulus = True
    else:
        lulus = False

    if login == True:
        print("Login berhasil")
    else:
        print("Login gagal")

    if lulus == True:
        print("Lulus")
    else:
        print("Tidak lulus")

proses("admin", "123", 80)