def compute_stats(data):
    if not data:
        print("Aucune donnée.")
        return {}

    fields = data[0].keys()
    stats = {}

    for field in fields:
        values = [row[field] for row in data]

        if all(isinstance(v, bool) for v in values):
            true_count = sum(1 for v in values if v is True)
            false_count = sum(1 for v in values if v is False)
            total = len(values)

            stats[field] = {
                "type": "boolean",
                "true_percent": (true_count / total) * 100,
                "false_percent": (false_count / total) * 100
            }
            continue

    
        if all(isinstance(v, (int, float)) for v in values):
            minimum = min(values)
            maximum = max(values)
            mean = sum(values) / len(values)

            stats[field] = {
                "type": "number",
                "min": minimum,
                "max": maximum,
                "mean": mean
            }
            continue

        if all(isinstance(v, list) for v in values):
            lengths = [len(v) for v in values]

            stats[field] = {
                "type": "list",
                "min_length": min(lengths),
                "max_length": max(lengths),
                "mean_length": sum(lengths) / len(lengths)
            }
            continue

        stats[field] = {
            "type": "string_or_other",
            "example": values[0]
        }

    return stats


data = [
    {
        "firstname": "Nina",
        "age": 21,
        "apprentice": True,
        "grades": [15, 18, 19]
    },
    {
        "firstname": "Amine",
        "age": 23,
        "apprentice": True,
        "grades": [12, 14]
    }
]

stats = compute_stats(data)
from pprint import pprint
pprint(stats)
