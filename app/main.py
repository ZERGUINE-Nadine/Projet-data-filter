import flet as ft
import data_io.api_io as api

from app.app_state import AppState
from app.pages.page_donnees      import build_sidebar_and_page_donnees
from app.pages.page_statistiques import build_page_statistiques
from app.pages.page_graphiques   import build_page_graphiques
from app.pages.page_conversions  import build_page_conversions

allowed_extensions = ["csv", "json", "xml", "yaml", "yml"]
export_options     = ["csv", "json", "xml", "yaml"]

# ----------- Couleurs ---------- #
text_white_color = "#E1E2E8"

border_color = "#43474e"

btn_dark_blue_bg_color = "#191C20"
btn_dark_blue_txt_color = "#A0CAFD"

btn_light_blue_bg_color = "#A0CAFD"
btn_light_blue_txt_color = "#A0CAFD"
# ------------------------------- #


def main(page: ft.Page):
    # --------------------------------------------------------------------------------------------- #
    # ---------------------------------------- Base Config ---------------------------------------- #
    # --------------------------------------------------------------------------------------------- #
    # base config
    page.title = "Data Filter"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    # Resolution default
    page.window_width = 1400
    page.window_height = 750

    # État global de l'application
    state = AppState()

    # --------------------------------------------------------------------------------------------- #
    # ----------------------------- Construction des différentes parties -------------------------- #
    # --------------------------------------------------------------------------------------------- #

    # Sidebar + page "Données"
    sidebar, page_donnees = build_sidebar_and_page_donnees(
        page=page,
        state=state,
        allowed_extensions=allowed_extensions,
        border_color=border_color,
    )

    # Page "Statistiques"
    page_statistiques = build_page_statistiques(page, state)

    # Page "Graphiques"
    page_graphique = build_page_graphiques(page, state)

    # Page "Conversions"
    page_conversions = build_page_conversions(
        page=page,
        state=state,
        export_options=export_options,
        allowed_extensions=allowed_extensions,
        border_color=border_color,
        btn_dark_blue_bg_color=btn_dark_blue_bg_color,
        btn_dark_blue_txt_color=btn_dark_blue_txt_color,
    )

    # Tabs principales
    pages_tabs = ft.Tabs(
        tabs=[
            ft.Tab(text="Données",      icon=ft.Icons.TABLE_CHART, content=page_donnees),
            ft.Tab(text="Statistiques", icon=ft.Icons.QUERY_STATS, content=page_statistiques),
            ft.Tab(text="Graphiques",   icon=ft.Icons.SSID_CHART,  content=page_graphique),
            ft.Tab(text="Conversions",  icon=ft.Icons.FILE_COPY,   content=page_conversions),
        ],
    )

    main_layout = ft.Row([
            sidebar,
            ft.VerticalDivider(thickness=2),
            ft.Container(
                expand=True,
                alignment=ft.alignment.top_center,
                content=pages_tabs,
            )],
        expand=True,
        spacing=20,
    )

    # Layout global
    page.add(main_layout)


if __name__ == "__main__":
    ft.app(target=main)
