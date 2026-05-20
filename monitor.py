import sys
import hashlib
import os

STATE_FILE = "file_state.txt"


def get_file_hash(path):
    try:
        with open(path, "rb") as f:
            data = f.read()
            return hashlib.md5(data).hexdigest()
    except:
        return None


def load_last_hash():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE, "r") as f:
        return f.read().strip()


def save_hash(hash_value):
    with open(STATE_FILE, "w") as f:
        f.write(hash_value)


def main():
    if len(sys.argv) < 2:
        print("Podaj ścieżkę do pliku!")
        return

    file_path = sys.argv[1]

    current_hash = get_file_hash(file_path)

    if current_hash is None:
        print("Błąd odczytu pliku!")
        return

    last_hash = load_last_hash()

    if last_hash is None:
        save_hash(current_hash)
        print("Pierwsze sprawdzenie - zapisano stan.")
    elif current_hash != last_hash:
        print("Zmieniło się")
        save_hash(current_hash)
    else:
        print("Nie zmieniło się")


if __name__ == "__main__":
    main()