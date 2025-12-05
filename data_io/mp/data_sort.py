from datetime import datetime
#import data_io.api_io as api

def parse_value(value):
    if value is None:
        return None

    v = value.strip()

   
    if v.lower() == "true":
        return True
    if v.lower() == "false":
        return False

   
    try:
        return int(v)
    except:
        pass

 
    try:
        return float(v)
    except:
        pass

   
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(v, fmt)
        except:
            pass

    if v.startswith("[") and v.endswith("]"):
        try:
            items = v[1:-1].split(",")
            return [parse_value(x) for x in items]
        except:
            pass

    return v


def sort_data(data, field, reverse=False):
    return sorted(data, key=lambda item: parse_value(item[field]), reverse=reverse)


def sort_menu(data):
    if not data:
        print("Aucune donnée à trier.")
        return data

    print("Champs disponibles pour le tri :")
    for key in data[0]:
        print("-", key)

    while True:
        field = input("Entrez le nom du champ à trier : ").strip()
        if field in data[0]:
            break
        print(" Champ invalide. Essayez encore.\n")

    while True:
        order = input("Ordre croissant (c) ou décroissant (d) ? ").strip().lower()
        if order in ("c", "d"):
            break
        print(" Choix invalide. Tapez seulement c ou d.\n")

    reverse = (order == "d")

    sorted_data = sort_data(data, field, reverse)

    print("\n Données triées !\n")
    for item in sorted_data:
        print(item)

    return sorted_data


#data = api.load_csv("../../data_sample/input/csv/students_sc.csv")

#data = sort_menu(data)
