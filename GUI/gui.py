import flet as ft
import data_io.api_io as api
from data_io.stats_data import compute_stats

allowed_extensions = ["csv", "json", "xml", "yaml", "yml"]
export_options     = ["csv", "json", "xml", "yaml"]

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

    # --------------------------------------------------------------------------------------------- #
    # ------------------------------------------ SideBar ------------------------------------------ #
    # --------------------------------------------------------------------------------------------- #

    # --------------------------------------------------------------- #
    # ---------------------------- File ----------------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    # Nom fichier
    file_label = ft.Text("Aucun fichier sélectionné", size=12,)
    # Titre table
    tab_title = ft.Text("Aucun fichier sélectionné", size=18, weight=ft.FontWeight.BOLD)
    # Données chargées
    loaded_data: list[dict] = []

    #data_table = ft.DataTable(columns=[], rows=[])
    data_table = ft.Row(
        controls=[ft.Text("Aucune donnée chargée")],
        scroll=ft.ScrollMode.ALWAYS,
    )

    def on_file_selected(e: ft.FilePickerResultEvent):
        nonlocal loaded_data

        if e.files:
            file_path = e.files[0].path
            file_label.value = file_path.split("\\")[-1]
            file_format = file_label.value.split(".")[-1].lower()

            match file_format:
                case "xml":
                    loaded_data = api.load_xml(file_path)
                case "yaml" | "yml":
                    loaded_data = api.load_yaml(file_path)
                case "json":
                    loaded_data = api.load_json(file_path)
                case "csv":
                    loaded_data = api.load_csv(file_path)
                case _:
                    file_label.value = "Format non supporté"
                    loaded_data = []
            data_table.controls = [make_table(loaded_data)]
            if loaded_data:
                stats = compute_stats(loaded_data)
                stats_container.controls = [make_stats_view(stats)]
            else:
                stats_container.controls = [ft.Text("Aucune donnée")]

        else:
            file_label.value = "Aucun fichier sélectionné"
            loaded_data = []
            data_table.controls = [make_table(loaded_data)]

        tab_title.value = file_label.value.split(".")[0]

        page.update()

    file_picker = ft.FilePicker(on_result=on_file_selected)
    page.overlay.append(file_picker)

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    choose_file_btn = ft.ElevatedButton(
        text="Choisir un fichier",
        icon=ft.Icons.UPLOAD_FILE,
        on_click=lambda e: file_picker.pick_files(
            allow_multiple=False,
            allowed_extensions=allowed_extensions,
        ),
    )

    files = ft.Container(
        content=ft.Column(
            [
                ft.Text("Fichier", size=20, weight=ft.FontWeight.BOLD),
                choose_file_btn,
                ft.Row([
                    ft.Text("Nom :", size=12),
                    file_label,
                    #loaded_data
                ])
            ]
        )
    )

    # --------------------------------------------------------------- #
    # --------------------------- Filter ---------------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    # TODO : LE BACK MDR LOGIQUE

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    filter = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("Créer un filtre", size=20, weight=ft.FontWeight.BOLD),
                ft.Button(
                    text="Ajouter le filtre",
                    icon=ft.Icons.FILTER_ALT,
                ),

            ], ft.MainAxisAlignment.SPACE_BETWEEN,),
            ft.Row([
                ft.Dropdown(
                    label="Champ",
                    options=[],
                    border_color="#43474e",
                    dense=True,
                    expand=6, #60% L
                ),
                ft.Dropdown(
                    # Opérateur, mais faut que ca rentre proprement dans l'ui
                    label="Op",
                    #text_style=ft.TextStyle(size=10),
                    options=[
                        ft.dropdown.Option("="),
                        ft.dropdown.Option("<"),
                        ft.dropdown.Option(">"),
                        ft.dropdown.Option("≤"),
                        ft.dropdown.Option("≥"),
                        ft.dropdown.Option("≠"),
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

    # --------------------------------------------------------------- #
    # -------------------------- Filter_lit ------------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #



    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    filter_list = ft.Container(
        content=ft.Column([
            ft.Text("Liste des filtres", size=20, weight=ft.FontWeight.BOLD),
            ft.Button(
                text="Sauvegarder les filtres",
                icon=ft.Icons.FILTER_ALT,
                expand=True,
            ),
        ])
    )

    # --------------------------------------------------------------- #
    # ---------------------- Filter_preset_lit ---------------------- #
    # --------------------------------------------------------------- #



    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #



    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    filter_preset_list = ft.Container(
        content=ft.Column([
            ft.Text("Presets de filtres", size=20, weight=ft.FontWeight.BOLD),
            ft.Button(
                text="Sauvegarder les filtres",
                icon=ft.Icons.FILTER_ALT,
                expand=True,
            ),
        ])
    )

    # ------------------------------- #
    sidebar = ft.Container(
        width=300,
        padding=0,
        content=ft.Column([
            files,
            ft.Divider(thickness=2),
            filter,
            ft.Divider(thickness=2),
            filter_list,
            ft.Divider(thickness=2),
            filter_preset_list,
            ft.Divider(thickness=2),
        ])
    )

    # --------------------------------------------------------------------------------------------- #
    # -------------------------------------------- Main ------------------------------------------- #
    # --------------------------------------------------------------------------------------------- #

    # --------------------------------------------------------------- #
    # ----------------------- Page : Données ------------------------ #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    def make_table(loaded_data: list[dict]) -> ft.Control:
        """
            List[dict] -> ft.DataTable
        """

        # Pas de data
        if not loaded_data:
            return ft.Text("Aucune donnée chargée")

        # Colonnes -> loaded_data[0].keys()
        columns = [
            ft.DataColumn(ft.Text(col))
            for col in loaded_data[0].keys()
        ]

        # Lignes = Values de chaque loaded_data[0].keys()
        rows = []
        for item in loaded_data:
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(item.get(col, ""))))
                        for col in loaded_data[0].keys()
                    ]
                )
            )

        return ft.DataTable(columns=columns, rows=rows,)

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    table_view = ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.ALWAYS)

    page_donnees = ft.Container(
        padding=20,
        expand=True,
        content=ft.Column([
            tab_title,
            ft.Divider(),
            table_view,
        ],scroll=ft.ScrollMode.ALWAYS,),
    )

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

    stats_container = ft.Column([], scroll=ft.ScrollMode.ALWAYS)

    page_statistiques = ft.Container(
        padding=20,
        content=stats_container,
    )

    # --------------------------------------------------------------- #
    # ----------------------- Page : Graphique ---------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    page_graphique = ft.Container(
        # TODO : Proposer plusieurs types de graphique et choisir les champs a ajouter
    )

    # --------------------------------------------------------------- #
    # ----------------------- Page : Conversions -------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #



    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    # Dropdown format d'export
    file_type_conversion_dropdown = ft.Dropdown(
        label="Format d'export",
        options=[ft.dropdown.Option(opt) for opt in export_options],
        border_color="#43474e",
        dense=True,
        width=220,
    )

    # Choisir un fichier
    choose_file_btn_conversion = ft.ElevatedButton(
        expand=True,
        width=float("inf"),
        on_click=lambda e: file_picker.pick_files(
            allow_multiple=False,
            allowed_extensions=allowed_extensions,
        ),
        style=ft.ButtonStyle(
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        content=ft.Column(
            [
                ft.Icon(ft.Icons.UPLOAD_FILE, size=40),
                ft.Text("Choisir un fichier", size=14, weight=ft.FontWeight.BOLD),
            ],
            spacing=10,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    # Bouton Convertir
    convert_btn = ft.FilledButton(
        width=float("inf"),
        content=ft.Row(
            [
                ft.Icon(ft.Icons.SWAP_HORIZ, size=20),
                ft.Text("Convertir le fichier", weight=ft.FontWeight.BOLD),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        style=ft.ButtonStyle(
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        on_click=lambda e: print("Conversion"),  # TODO: à remplacer
    )

    page_conversions = ft.Container(
        padding=60,
        expand=True,
        content=ft.Container(
            padding=40,
            border_radius=8,
            border=ft.border.all(1, "#43474E"),
            expand=True,
            alignment=ft.alignment.center,
            content=ft.Column(
                [

                    # Dropdown choix du type de l'export
                    ft.Row(
                        [
                        file_label,
                        file_type_conversion_dropdown
                        ],alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),

                    #ft.Column([
                    #    # Choisir un fichier
                    #    ft.Container(
                    #        expand=True,
                    #        alignment=ft.alignment.center,
                    #        content=ft.Container(
                    #            content=choose_file_btn_conversion,
                    #        ),
                    #    ),
#
                    #    # Convertir le fichier
                    #    ft.Container(
                    #        content=convert_btn,
                    #        width=float("inf"),
                    #    ),
                    #]),

                    choose_file_btn_conversion,
                    convert_btn
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                expand=True,
                spacing=40,
            ),
        )
    )

    # --------------------------------------------------------------- #
    # ----------------------- Page : Main --------------------------- #
    # --------------------------------------------------------------- #

    pages = ft.Tabs(
        tabs=[
            ft.Tab(text="Données",      icon=ft.Icons.TABLE_CHART, content=page_donnees),
            ft.Tab(text="Statistiques", icon=ft.Icons.QUERY_STATS, content=page_statistiques),
            ft.Tab(text="Graphiques",   icon=ft.Icons.SSID_CHART,  content=page_graphique),
            ft.Tab(text="Conversions",  icon=ft.Icons.FILE_COPY,   content=page_conversions),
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
    page.add(main)


if __name__ == "__main__":
    ft.app(target=main)
