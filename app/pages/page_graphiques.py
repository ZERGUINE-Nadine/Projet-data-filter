import flet as ft
from app.app_state import AppState


def build_page_graphiques(page: ft.Page, state: AppState) -> ft.Control:
    # --------------------------------------------------------------- #
    # ----------------------- Page : Graphique ---------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #
    # (Rien pour l'instant)

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    text_test = ft.Text("Texte", size=30)

    page_graphique = ft.Container(
        text_test
        # TODO : Proposer plusieurs types de graphique et choisir les champs a ajouter | Nadine
    )

    return page_graphique
