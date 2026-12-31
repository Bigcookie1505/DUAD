
import csv
from pathlib import Path


def get_video_games():
    video_games = []
    amount = int(input("How many video games do you want to add? "))

    for index in range(amount):
        print(f"\nVideo game #{index + 1}")

        name = input("Enter the name: ")
        genre = input("Enter the genre: ")
        developer = input("Enter the developer: ")
        rating = input("Enter the ESRB rating: ")

        video_game = {
            "nombre": name,
            "genero": genre,
            "desarrollador": developer,
            "clasificacion": rating
        }

        video_games.append(video_game)

    return video_games


def save_video_games(folder, video_games):
    headers = ["nombre", "genero", "desarrollador", "clasificacion"]

    with open(folder / "video_games_tabs.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers, delimiter="\t")
        writer.writeheader()
        writer.writerows(video_games)


def main():
    folder = Path(__file__).parent

    video_games = get_video_games()
    save_video_games(folder, video_games)

    print("\nVideo games saved successfully!")


if __name__ == "__main__":
    main()
