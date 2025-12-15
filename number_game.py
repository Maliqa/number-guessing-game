import random

def play_game():
    print("=== Number Guessing Game ===")
    print("Saya sudah memilih angka dari 1 sampai 100.")
    print("Coba tebak angkanya!")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Masukkan tebakan kamu: "))
        except ValueError:
            print("Masukkan angka yang valid!")
            continue

        attempts += 1

        if guess < number:
            print("Terlalu kecil! 🔽")
        elif guess > number:
            print("Terlalu besar! 🔼")
        else:
            print(f"Benar! 🎉 Kamu menebak angka {number} dalam {attempts} percobaan.")
            break


if __name__ == "__main__":
    play_game()
