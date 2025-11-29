import csv
import os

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



def save_csv(filename, data, sep=','):
  
    if not data:
        print("Aucune donnée à sauvegarder.")
        return
    
    folder = "../data-sample/output/csv"
    os.makedirs(folder, exist_ok=True)   
    
    path = os.path.join(folder, filename)

 
    fieldnames = list(data[0].keys())

    with open(path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=sep)
        writer.writeheader()
        writer.writerows(data)

    print(f" Fichier sauvegardé dans : {path}")


#test
data = [
    {"firstname": "Nina", "age": 21, "apprentice": True},
    {"firstname": "Amine", "age": 23, "apprentice": False}
]

save_csv("output.csv", data, sep=';')
