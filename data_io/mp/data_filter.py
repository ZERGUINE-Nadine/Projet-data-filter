
def compare(value, op, target):
    if op == ">": return value > target
    if op == "<": return value < target
    if op == "==": return value == target
    if op == "!=": return value != target
    if op == ">=": return value >= target
    if op == "<=": return value <= target
    raise ValueError("Opérateur invalide")


def filter_field(data, field, op, value):
    result = []
    for item in data:
        if compare(item[field], op, value):
            result.append(item)
    return result


def filter_str(data, field, mode, value):
    result = []

    for item in data:
        text = item[field]

        if mode == "contains" and value in text:
            result.append(item)
        elif mode == "startswith" and text.startswith(value):
            result.append(item)
        elif mode == "endswith" and text.endswith(value):
            result.append(item)

        # qu'est-ce que c'est ca ? (message de Flavien)
        elif mode == "lex" and compare(text, ">", value):
            result.append(item)

    return result


def filter_list(data, field, rule, op, value):

    def metric(lst):
        if rule == "len": return len(lst)
        if rule == "min": return min(lst)
        if rule == "max": return max(lst)
        if rule == "avg": return sum(lst) / len(lst)
        if rule == "all": return all(x > value for x in lst)

    result = []

    for item in data:
        val = metric(item[field])

        if rule == "all":
            if val:
                result.append(item)
        else:
            if compare(val, op, value):
                result.append(item)

    return result


def filter_compare_fields(data, f1, op, f2):
    result = []

    for item in data:
        if compare(item[f1], op, item[f2]):
            result.append(item)

    return result


def filter_global_value(data, seuil):
    result = []

    for item in data:
        total = item["prix"] * item["quantite"]
        if total > seuil:
            result.append(item)

    return result


def filter_above_average(data, field):
    avg = sum(item[field] for item in data) / len(data)
    return [item for item in data if item[field] > avg]


def filter_under_percentile(data, field, p=0.75):
    values = sorted(item[field] for item in data)
    index = int(len(values) * p)
    seuil = values[index]
    return [item for item in data if item[field] < seuil]