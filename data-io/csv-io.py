import csv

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


data = load_csv("files/item_comma.csv")
print(data)
