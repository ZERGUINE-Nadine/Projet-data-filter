import flet as ft
allowed_extensions = ["csv", "json", "xml", "yaml", "yml"]

def main(page: ft.Page):
    # Base config
    page.title = "Data Filter"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    # Resolution default
    page.window_width = 1400
    page.window_height = 750


    files = ft.Container(
        content=ft.Column([
            ft.Text("Fichier", size=20, weight=ft.FontWeight.BOLD),

            ft.ElevatedButton(
                text="Choisir un fichier",
                icon=ft.Icons.UPLOAD_FILE,
                on_click=lambda e: ft.FilePicker().pick_files(
                    allow_multiple=False,
                    allowed_extensions=allowed_extensions,
                ),
            )]
        )
    )

    filter = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("Créer un filtre", size=20, weight=ft.FontWeight.BOLD),
            ]),
            ft.Row([
                ft.Dropdown(
                    label="Champ",
                    options=[
                        ft.dropdown.Option("Colonne 1"),
                        ft.dropdown.Option("Colonne 2"),
                    ],
                    border_color="#43474e",
                    dense=True,
                    expand=6, #60% L
                ),
                ft.Dropdown(
                    label="Op",
                    options=[
                        ft.dropdown.Option("="),
                        ft.dropdown.Option(">"),
                    ],
                    border_color="#43474e",
                    dense=True,
                    expand=4, #40% L
                ),
            ]),
            ft.TextField(
                label="Valeur",
                border_color="#43474e",
                expand=True,
                dense=True,
            )
        ])
    )

    sidebar = ft.Container(
        width=300,
        padding=0,
        content=ft.Column([
            files,
            ft.Divider(thickness=2),
            filter,
            ft.Divider(thickness=2),
        ])
    )

    # Contenu des pages du main
    page_donnees = ft.Container(
        # TODO : Visualisation sous forme de tab des data chargés
    )
    page_statistiques = ft.Container(
        # TODO : Stats du tableau (maybe avoir un menu de stats a afficher
    )
    page_graphique = ft.Container(
        # TODO : Proposer plusieurs types de graphique et choisir les champs a ajouter
    )
    page_convertions = ft.Container(
        # TODO : Convertsion d'un fichier a l'autre
    )

    pages = ft.Tabs(
        tabs=[
            ft.Tab(text="Données",      icon=ft.Icons.TABLE_CHART, content=page_donnees),
            ft.Tab(text="Statistiques", icon=ft.Icons.QUERY_STATS, content=page_statistiques),
            ft.Tab(text="Graphiques",   icon=ft.Icons.SSID_CHART,  content=page_graphique),
            ft.Tab(text="Convertions",  icon=ft.Icons.FILE_COPY,   content=page_convertions),
        ],
    )



    main = ft.Row([
            sidebar,
            ft.VerticalDivider(thickness=2),
            ft.Container(
                expand=True,
                alignment=ft.alignment.top_center,
                content=pages,
            )],
        expand=True,
        spacing=20,
    )

    # Layout global
    page.add(
        ft.Column(
    [
                main,
            ],
            expand=True,
        )
    )


if __name__ == "__main__":
    ft.app(target=main)
