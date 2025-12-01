def compute_stats(data):
    if not data:
        print("Aucune donnée.")
        return {}

    fields = data[0].keys()
    stats = {}

    for field in fields:
        values = [row[field] for row in data]

        if all(isinstance(v, bool) for v in values):
            true_count = sum(v is True for v in values)
            false_count = sum(v is False for v in values)
            total = len(values)

            stats[field] = {
                "type": "boolean",
                "true_percent": (true_count / total) * 100,
                "false_percent": (false_count / total) * 100
            }
            continue

        if all(isinstance(v, (int, float)) for v in values):
            stats[field] = {
                "type": "number",
                "min": min(values),
                "max": max(values),
                "mean": sum(values) / len(values)
            }
            continue

        if all(isinstance(v, list) for v in values):

            if all(all(isinstance(x, (int, float)) for x in v) for v in values):
                flat = [x for sub in values for x in sub]

                stats[field] = {
                    "type": "number_list",
                    "min": min(flat),
                    "max": max(flat),
                    "mean": sum(flat) / len(flat),
                }
            else:
                # listes NON numériques
                stats[field] = {
                    "type": "list_other",
                    "min_length": min(len(v) for v in values),
                    "max_length": max(len(v) for v in values),
                    "mean_length": sum(len(v) for v in values) / len(values),
                }
            continue

        if all(isinstance(v, str) for v in values):
            stats[field] = {
                "type": "string",
                "min_length": min(len(v) for v in values),
                "max_length": max(len(v) for v in values),
                "mean_length": sum(len(v) for v in values) / len(values),
                "example": values[0],
            }
            continue

        stats[field] = {
            "type": "string_or_other",
            "example": values[0]
        }

    return stats
