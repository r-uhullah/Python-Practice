import random

piano_melody = [
    "C4",
    "E4",
    "G4",
    "E4",
    "A4",
    "G4",
    "E4",
    "D4",
    "C4",
    "E4",
    "G4",
    "B4",
    "A4",
    "G4",
    "E4",
    "G4",
    "F4",
    "A4",
    "C5",
    "A4",
    "G4",
    "E4",
    "D4",
    "E4",
    "C4",
    "G3",
    "C4",
    "E4",
    "G4",
    "E4",
    "D4",
    "C4",
]
moody_piano = [
    "A3",
    "C4",
    "E4",
    "A4",
    "G4",
    "E4",
    "REST",
    "E4",
    "F3",
    "A3",
    "C4",
    "F4",
    "E4",
    "C4",
    "REST",
    "C4",
    "C3",
    "G3",
    "C4",
    "E4",
    "D4",
    "C4",
    "REST",
    "B3",
    "G3",
    "B3",
    "D4",
    "G4",
    "F4",
    "D4",
    "B3",
    "REST",
]


def show_menu():
    print("\n==============================")
    print("       Music Genrator")
    print("==============================")
    print("\n1. Genrate Uplifting Music")
    print("2. Genrate Chill Music")
    print("0. Exit")

    while True:
        user_choice = None
        try:
            user_choice = int(input("-->  "))

            if 0 <= user_choice <= 2:
                break
        except ValueError as error:
            print(f"Invalid! {error}")

    return user_choice


def genrate_uplifting_music(piano_melody, length):
    genrated_music = [random.choice(piano_melody)]

    for _ in range(length):
        genrated_music.append(random.choice(piano_melody))

    return genrated_music


def main():
    while True:
        user_choice = show_menu()

        if user_choice == 0:
            print("Goodbye!")
            break
        elif user_choice == 1:
            try:
                length = int(input("Enter of length of keys to be genrated: "))
            except ValueError as error:
                print(f"Invalid! {error}")

            uplift_music = genrate_uplifting_music(piano_melody, length=10)
            print(uplift_music)
        elif user_choice == 2:
            print("2")


if __name__ == "__main__":
    main()
