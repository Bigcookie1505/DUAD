
import json
from pathlib import Path


def read_pokemons(folder):
    with open(folder / "pokemons.json", "r", encoding="utf-8") as file:
        pokemons = json.load(file)

    return pokemons


def get_pokemon_skills():
    skills = []

    for index in range(4):
        skill = input(f"Enter skill #{index + 1}: ")
        skills.append(skill)

    return skills


def get_pokemon_stats():
    stats = {
        "hp": int(input("Enter HP: ")),
        "attack": int(input("Enter attack: ")),
        "defense": int(input("Enter defense: ")),
        "sp_attack": int(input("Enter special attack: ")),
        "sp_defense": int(input("Enter special defense: ")),
        "speed": int(input("Enter speed: "))
    }

    return stats


def get_new_pokemon():
    name = input("Enter Pokemon name: ")
    pokemon_type = input("Enter Pokemon type: ")
    level = int(input("Enter Pokemon level: "))
    weight = float(input("Enter Pokemon weight in kg: "))

    shiny = input("Is the Pokemon shiny? (yes/no): ")
    is_shiny = shiny.strip().lower() == "yes"

    held_item = input("Enter held item (leave empty if none): ")

    if held_item.strip() == "":
        held_item = None

    skills = get_pokemon_skills()
    stats = get_pokemon_stats()

    pokemon = {
        "name": name,
        "type": pokemon_type,
        "level": level,
        "weight_kg": weight,
        "is_shiny": is_shiny,
        "held_item": held_item,
        "skills": skills,
        "stats": stats
    }

    return pokemon


def save_pokemons(folder, pokemons):
    with open(folder / "pokemons.json", "w", encoding="utf-8") as file:
        json.dump(pokemons, file, indent=4)


def main():
    folder = Path(__file__).parent

    pokemons = read_pokemons(folder)
    new_pokemon = get_new_pokemon()

    pokemons.append(new_pokemon)

    save_pokemons(folder, pokemons)

    print("\nPokemon added successfully!")


if __name__ == "__main__":
    main()
