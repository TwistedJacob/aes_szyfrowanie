# import potrzebnych bibliotek
from cryptography.fernet import Fernet

# -----------------------------------------
# KROK 1 - generowanie klucza AES
# -----------------------------------------

# wygenerowanie klucza
key = Fernet.generate_key()

# zapis klucza do pliku
with open("secret.key", "wb") as key_file:
    key_file.write(key)

print("Klucz zapisano do pliku secret.key")

# -----------------------------------------
# KROK 2 - wczytanie pliku tekstowego
# -----------------------------------------

# otwarcie pliku do odczytu
with open("tekst.txt", "rb") as file:
    original_data = file.read()

print("Wczytano plik tekst.txt")

# -----------------------------------------
# KROK 3 - szyfrowanie danych
# -----------------------------------------

# utworzenie obiektu szyfrującego
fernet = Fernet(key)

# zaszyfrowanie danych
encrypted_data = fernet.encrypt(original_data)

print("Plik został zaszyfrowany")

# -----------------------------------------
# KROK 4 - zapis zaszyfrowanego pliku
# -----------------------------------------

# zapis danych do nowego pliku
with open("encrypted.txt", "wb") as encrypted_file:
    encrypted_file.write(encrypted_data)

print("Zapisano zaszyfrowany plik encrypted.txt")