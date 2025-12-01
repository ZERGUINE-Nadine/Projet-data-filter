import csv
import os
from pathlib import Path
from data_io.json_io import load_json
POSSIBLE_SEPARATORS = [';', ',', '.', '/', '!', '§', '%', '*', '$', '|', ':']

def detect_separator(sample):
    for sep in POSSIBLE_SEPARATORS:
        if sep in sample:
            return sep
    return ','

def load_csv(path):
    with open(path, 'r', encoding='utf-8') as f:
        sample = f.read(500)
        f.seek(0)

    
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters="".join(POSSIBLE_SEPARATORS))
            sep = dialect.delimiter
        except:
            sep = detect_separator(sample)

        reader = csv.DictReader(f, delimiter=sep)
        data = [dict(row) for row in reader]

    return data

def save_csv(data: list[dict], filepath: str) -> None:

    if not isinstance(data, list):
        raise ValueError("Les données doivent être une liste.")

    if len(data) == 0:
        raise ValueError("Impossible de sauvegarder un CSV vide.")

    Path(filepath).parent.mkdir(parents=True, exist_ok=True)

    fieldnames = data[0].keys()

    with open(filepath, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(data)

    print(f" Données sauvegardées dans {filepath}")



if __name__ == "__main__":
    from data_io.json_io import load_json


    students = load_json("data_sample/input/json/students.json")

    save_csv(students, "data_sample/output/csv/students_test.csv")
