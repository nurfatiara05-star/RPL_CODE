def is_login(username, password):
    return username == "admin" and password == "123"

def is_lulus(nilai):
    return nilai > 60

# proses
login_status = is_login("admin", "123")
lulus_status = is_lulus(80)

# output
if login_status:
    print("Login berhasil")
else:
    print("Login gagal")

if lulus_status:
    print("Lulus")
else:
    print("Tidak lulus")

