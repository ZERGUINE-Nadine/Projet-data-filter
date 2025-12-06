import json
from pathlib import Path


def load_json(filepath: str) -> list[dict]:
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Les données doivent être une liste.")

        if not all(isinstance(item, dict) for item in data):
            raise ValueError("Chaque élément doit être un dictionnaire.")

        return data

    except FileNotFoundError:
        print(f"Fichier introuvable : {filepath}")
        return []

    except json.JSONDecodeError:
        print(f" Le fichier JSON est mal formé : {filepath}")
        return []


def save_json(data: list[dict], filepath: str) -> None:

    if not isinstance(data, list):
        raise ValueError("Les données doivent être une liste.")

    Path(filepath).parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

    print(f" Données sauvegardées dans {filepath}")


# EXEMPLE D'UTILISATION

if __name__ == "__main__":
    students = load_json("../../data_sample/input/json/students.json")
    items = load_json("../../data_sample/input/json/items.json")

    print("Données chargées")

    save_json(students, "../../data_sample/output/json/students_copy.json")
    save_json(items, "../../data_sample/output/json/items_copy.json")
