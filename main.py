
import requests

def ambil_user(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        return response.json()
    else:
        return None


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        return response.json()
    else:
        return None


def tampilkan_profil(data):
    print("\n===== PROFIL GITHUB =====")
    print("Username          :", data["login"])
    print("Nama              :", data["name"])
    print("Jumlah Repository:", data["public_repos"])
    print("Followers         :", data["followers"])
    print("Following         :", data["following"])
    print("Tanggal Dibuat    :", data["created_at"])


# Program Utama
username = input("Masukkan username GitHub: ")

data_user = ambil_user(username)

if data_user is None:
    print("User tidak ditemukan!")
else:
    tampilkan_profil(data_user)

    data_repo = ambil_repo(username)

    if data_repo is not None:
        print("\n===== 5 REPOSITORY PERTAMA =====")

        for repo in data_repo[:5]:
            print("Nama Repository :", repo["name"])
            print("Bahasa          :", repo["language"])
            print("----------------------------")
    else:
        print("Gagal mengambil daftar repository.")
