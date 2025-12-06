import flet as ft
import data_io.api_io as api
allowed_extensions = ["csv", "json", "xml", "yaml", "yml"]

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
    numeric_fields = []

    def detect_numeric_fields(data):
      if not data:
        return []
      return [k for k, v in data[0].items() if isinstance(v, (int, float))]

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
                    loaded_data = []
                case _:
                    file_label.value = "Format non supporté"
                    loaded_data = []
            data_table.controls = [make_table(loaded_data)]
        else:
            file_label.value = "Aucun fichier sélectionné"
            loaded_data = []
            data_table.controls = [make_table(loaded_data)]

        tab_title.value = file_label.value.split(".")[0]

        numeric_fields.clear()
        numeric_fields.extend(detect_numeric_fields(loaded_data))

        field_selector.options = [ft.dropdown.Option(f) for f in numeric_fields]
        field_selector.value = None

        update_chart()

        page.update()

    file_picker = ft.FilePicker(on_result=on_file_selected)
    page.overlay.append(file_picker)

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #
    files = ft.Container(
        content=ft.Column(
            [
                ft.Text("Fichier", size=20, weight=ft.FontWeight.BOLD),

                ft.ElevatedButton(
                    text="Choisir un fichier",
                    icon=ft.Icons.UPLOAD_FILE,
                    on_click=lambda e: file_picker.pick_files(
                        allow_multiple=False,
                        allowed_extensions=allowed_extensions,
                    ),
                ),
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

    # --------------------------------------------------------------- #
    # ----------------------- Page : Statistiques ------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    page_statistiques = ft.Container(
        # TODO : Stats du tableau (maybe avoir un menu de stats a afficher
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



    # --------------------------------------------------------------- #
    # ----------------------- Page : Graphique ---------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    def update_chart():
        chart_container.content = None

        if not loaded_data or not field_selector.value:
            chart_container.content = ft.Text("Aucun graphique à afficher")
            page.update()
            return

        values = [
            item[field_selector.value]
            for item in loaded_data
            if isinstance(item.get(field_selector.value), (int, float))
        ]

        if not values:
            chart_container.content = ft.Text("Aucun graphique à afficher")
            page.update()
            return


        x_ticks = [
            ft.ChartAxisLabel(value=i, label=ft.Text(str(i), size=11))
            for i in range(len(values))
        ]

        y_ticks = [
            ft.ChartAxisLabel(value=i, label=ft.Text(str(i), size=11))
            for i in range(int(min(values)), int(max(values)) + 1)
        ]

        # --- GRAPHIQUE ---
        if chart_type_selector.value == "Bar":
            bars = [
                ft.BarChartGroup(
                    x=i,
                    bar_rods=[ft.BarChartRod(from_y=0, to_y=v, width=20)],
                )
                for i, v in enumerate(values)
            ]

            chart = ft.BarChart(
                bar_groups=bars,
                bottom_axis=ft.ChartAxis(labels=x_ticks),
                left_axis=ft.ChartAxis(labels=y_ticks),
                min_x=0,
                max_x=len(values) - 1,
                min_y=min(values),
                max_y=max(values),
                width=900,
                height=400,
                border=ft.border.all(1, ft.Colors.GREY),
            )

        else:
            points = [ft.LineChartDataPoint(i, v) for i, v in enumerate(values)]

            chart = ft.LineChart(
                data_series=[ft.LineChartData(data_points=points)],
                bottom_axis=ft.ChartAxis(labels=x_ticks),
                left_axis=ft.ChartAxis(labels=y_ticks),
                min_x=0,
                max_x=len(values) - 1,
                min_y=min(values),
                max_y=max(values),
                width=900,
                height=400,
            )


        chart_container.content = chart
        page.update()

    # TODO : Pas fan du rendu + c'est pas encore fonctionnel

    format_selector = ft.Dropdown(
        label="Format d'export",
        options=[
            ft.dropdown.Option("csv"),
            ft.dropdown.Option("json"),
            ft.dropdown.Option("xml"),
            ft.dropdown.Option("yaml"),
        ],
        width = 150,
        border_color="#43474e",
    )

    # BTN

    upload_btn = ft.ElevatedButton(
        width =90,
        height=90,
        content=ft.Column(
            [
                ft.Icon(ft.Icons.UPLOAD_FILE, size=28),
                ft.Text("Importer", size=14, weight=ft.FontWeight.BOLD),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=4,
        ),
        style=ft.ButtonStyle(
            padding=0,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        on_click=lambda e: print("Import"),
    )

    download_btn = ft.ElevatedButton(
        width =90,
        height=90,
        content=ft.Column(
            [
                ft.Icon(ft.Icons.DOWNLOAD, size=28),
                ft.Text("Exporter", size=14, weight=ft.FontWeight.BOLD),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=4,
        ),
        style=ft.ButtonStyle(
            padding=0,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        on_click=lambda e: print("Export"),
    )

    page_convertions = ft.Container(
        padding=20,
        content=ft.Row(
            [
                upload_btn,
                ft.Icon(ft.Icons.ARROW_RIGHT_ALT),
                format_selector,
                ft.Icon(ft.Icons.ARROW_RIGHT_ALT),
                download_btn,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=40,
        ),
    )

    # --------------------------------------------------------------- #
    # ----------------------- Page : Main --------------------------- #
    # --------------------------------------------------------------- #
    # -------------------------------
    # ------------ Front ------------
    # -------------------------------

    chart_container = ft.Container()

    chart_type_selector = ft.Dropdown(
        label="Type de graphique",
        options=[ft.dropdown.Option("Bar"), ft.dropdown.Option("Line")],
        width=200,
        border_color="#43474e",
        on_change=lambda e: update_chart(),
    )

    field_selector = ft.Dropdown(
        label="Champ numérique",
        options=[],
        width=200,
        border_color="#43474e",
        on_change=lambda e: update_chart(),
    )

    page_graphique = ft.Container(
        padding=20,
        content=ft.Column([
            ft.Row([chart_type_selector, field_selector], spacing=20),
            ft.Divider(),
            chart_container
        ])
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
    page.add(main)


if __name__ == "__main__":
    ft.app(target=main)
