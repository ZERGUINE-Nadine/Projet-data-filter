import flet as ft
from app.app_state import AppState


# ------------------------------- #
# ------------- Back ------------ #
# ------------------------------- #

def make_stats_view(stats: dict) -> ft.Control:
    if not stats:
        return ft.Text("Aucune statistique à afficher")

    rows = []

    for field, info in stats.items():
        rows.append(ft.Text(f"• {field}", size=16, weight=ft.FontWeight.BOLD))

        match info["type"]:

            case "number":
                rows.append(ft.Text(f"  - Min : {info['min']}"))
                rows.append(ft.Text(f"  - Max : {info['max']}"))
                rows.append(ft.Text(f"  - Moyenne : {round(info['mean'], 2)}"))

            case "number_list":
                rows.append(ft.Text(f"  - Min : {info['min']}"))
                rows.append(ft.Text(f"  - Max : {info['max']}"))
                rows.append(ft.Text(f"  - Moyenne : {round(info['mean'], 2)}"))

            case "list_other":
                rows.append(ft.Text(f"  - Taille min : {info['min_length']}"))
                rows.append(ft.Text(f"  - Taille max : {info['max_length']}"))
                rows.append(ft.Text(f"  - Taille moyenne : {round(info['mean_length'], 2)}"))

            case "string":
                rows.append(ft.Text(f"  - Longueur min : {info['min_length']}"))
                rows.append(ft.Text(f"  - Longueur max : {info['max_length']}"))
                rows.append(ft.Text(f"  - Longueur moyenne : {round(info['mean_length'], 2)}"))
                rows.append(ft.Text(f"  - Exemple : {info['example']}"))

            case "boolean":
                rows.append(ft.Text(f"  - % True : {round(info['true_percent'], 2)}%"))
                rows.append(ft.Text(f"  - % False : {round(info['false_percent'], 2)}%"))

            case _:
                rows.append(ft.Text(f"  - Exemple : {info['example']}"))

        rows.append(ft.Divider())

    return ft.Column(rows, scroll=ft.ScrollMode.ALWAYS)

def build_page_statistiques(page: ft.Page, state: AppState) -> ft.Control:
    # --------------------------------------------------------------- #
    # ----------------------- Page : Statistiques ------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    stats_container = state.stats_container

    page_statistiques = ft.Container(
        # TODO : Stats du tableau (maybe avoir un menu de stats a afficher
        padding=20,
        content=stats_container,
    )

    return page_statistiques
