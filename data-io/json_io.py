import json
from typing import List, Dict, Any
from pathlib import Path


def load_json(filepath: str) -> List[Dict[str, Any]]:
    """
    Charge des données depuis un fichier JSON.

    Args:
        filepath: Chemin vers le fichier JSON

    Returns:
        Liste de dictionnaires contenant les données
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Les données doivent être une liste.")

        if not all(isinstance(item, dict) for item in data):
            raise ValueError("Chaque élément doit être un dictionnaire.")

        return data

    except FileNotFoundError:
        print(f"[ERREUR] Fichier introuvable : {filepath}")
        return []

    except json.JSONDecodeError:
        print(f"[ERREUR] Le fichier JSON est mal formé : {filepath}")
        return []


def save_json(data: List[Dict[str, Any]], filepath: str) -> None:
    """
    Sauvegarde des données dans un fichier JSON.

    Args:
        data: Liste de dictionnaires à sauvegarder
        filepath: Chemin vers le fichier JSON
    """
    if not isinstance(data, list):
        raise ValueError("Les données doivent être une liste.")

    Path(filepath).parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

    print(f"[OK] Données sauvegardées dans {filepath}")


# EXEMPLE D'UTILISATION

if __name__ == "__main__":
    students = load_json("../data-sample/json/students.json")
    items = load_json("../data-sample/json/items.json")

    print("✓ Données chargées")

    save_json(students, "../output/students_copy.json")
    save_json(items, "../output/items_copy.json")

