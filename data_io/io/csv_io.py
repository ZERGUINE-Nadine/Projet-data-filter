import csv
from pathlib import Path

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

        # try automatic detection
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

    #print(f" Données sauvegardées dans {filepath}")