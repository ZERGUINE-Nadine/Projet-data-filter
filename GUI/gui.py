import flet as ft
from flet.core.types import MainAxisAlignment

import data_io.api_io as api
from data_filter.filter import *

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
    file_label_conversion = ft.Text("Aucun fichier sélectionné", size=20,)
    # Titre table
    tab_title = ft.Text("Aucun fichier sélectionné", size=18, weight=ft.FontWeight.BOLD)
    # Données chargées
    loaded_data: list[dict] = []
    # Données actuellement utilisé et montré (pour filtre)
    current_data: list[dict] = []

    #data_table = ft.DataTable(columns=[], rows=[])
    data_table = ft.Row(
        controls=[ft.Text("Aucune donnée chargée")],
        scroll=ft.ScrollMode.ALWAYS,
    )

    def on_file_selected(e: ft.FilePickerResultEvent):
        nonlocal loaded_data, current_data

        if e.files:
            file_path = e.files[0].path
            file_label.value = file_path.split("\\")[-1]
            file_label_conversion.value = file_path.split("\\")[-1]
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

            current_data = loaded_data
            data_table.controls = [make_table(current_data)]
        else:
            file_label.value = "Aucun fichier sélectionné"
            loaded_data = []
            current_data = []
            data_table.controls = [make_table(loaded_data)]

        # Remplir le dropdwon "champ" avec les entetes (key du premier dico (loaded_data[0].key))
        if loaded_data:
            cols = list(loaded_data[0].keys())
            field_dropdown.options = [ft.dropdown.Option(col) for col in cols]
        else:
            field_dropdown.options = []

        field_dropdown.value = None  # on reset la sélection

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

    def apply_filter(e: ft.ControlEvent):
        nonlocal loaded_data, current_data, active_filters

        # Pas de data ?
        if not loaded_data:
            page.snack_bar = ft.SnackBar(ft.Text("Aucune donnée chargée à filtrer."))
            page.snack_bar.open = True
            page.update()
            return

        field = field_dropdown.value
        op = operator_dropdown.value
        raw_value = value_field.value

        # Champs de filtre vide ?
        if not field or not op or raw_value == "":
            page.snack_bar = ft.SnackBar(ft.Text("Champ, opérateur ou valeur manquants."))
            page.snack_bar.open = True
            page.update()
            return

        # Nettoyage (sensé etre nettoyé dans le io, mais pas fais pour csv et json)
        first_value = loaded_data[0].get(field)

        # Bool ?
        if isinstance(first_value, bool):
            txt = raw_value.strip().lower()
            if txt in ("True","true", "vrai", "yes", "oui", "1"):
                value = True
            elif txt in ("True","false", "faux", "no", "non", "0"):
                value = False
            else:
                page.snack_bar = ft.SnackBar(ft.Text("Pas un Bool"))
                page.snack_bar.open = True
                page.update()
                return

        # Num ? puis Text ?
        else:
            # Tentative de conversion numérique, sinon string
            value: object = raw_value
            try:
                if "." in raw_value:
                    value = float(raw_value)
                else:
                    value = int(raw_value)
            except ValueError:
                # pas un nombre → on laisse en string
                value = raw_value

        # Ajouter filtre a liste de fitre
        active_filters.append({
            "field": field,
            "op": op,
            "value": value,
            "raw_value": raw_value,  # pour l’affichage
        })

        # Refresh de current data avec tout les filtres de active filter
        current_data = loaded_data
        for filter in active_filters:
            try:
                current_data = filter_field(
                    current_data,
                    filter["field"],
                    filter["op"],
                    filter["value"],
                )
            except Exception as ex:
                page.snack_bar = ft.SnackBar(ft.Text(f"Erreur filtre {filter['field']} {filter['op']} {filter['raw_value']} : {ex}"))
                page.snack_bar.open = True
                page.update()
                return

        # Refresh affichage tab
        data_table.controls = [make_table(current_data)]

        # Refresh affichage liste filtres (filters_view)
        index = len(active_filters) - 1  # index du filtre ajouté

        filters_view.controls.append(
            ft.Row(
                [
                    ft.IconButton(
                        icon=ft.Icons.DELETE,
                        icon_size=18,
                        icon_color="#ff6b6b",
                        on_click=lambda e, i=index: remove_filter(i)
                    ),
                    ft.Text(f"{field} {op} {raw_value}", size=12),
                ],
                #alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            )
        )

        page.update()

    def update_operator_options():
        nonlocal current_data

        first_value = loaded_data[0][field_dropdown.value]
        print(first_value)

        # Si aucun champ sélectionné -> Rien dans le dropdown OP
        if not field_dropdown.value:
            operator_dropdown.value = None
            page.update()
            return
        # Sinon
        else :
            # Si Bool
            if isinstance(first_value, bool) :
                operator_dropdown.options = [
                    ft.dropdown.Option(text="Est", key="=="),
                    ft.dropdown.Option(text="N'est pas", key="!="),
                ]
            # Si Reel
            elif isinstance(first_value, (int, float)):
                operator_dropdown.options = [
                    ft.dropdown.Option(text="=", key="=="),
                    ft.dropdown.Option("<"),
                    ft.dropdown.Option(">"),
                    ft.dropdown.Option(text="≤", key="<="),
                    ft.dropdown.Option(text="≥", key=">="),
                    ft.dropdown.Option(text="≠", key="!="),
                ]
            # Sinon texte
            elif isinstance(first_value, str):
                operator_dropdown.options = [
                    ft.dropdown.Option(text="Contient", key="contains"),
                    ft.dropdown.Option(text="Commence par", key="startswith"),
                    ft.dropdown.Option(text="Finit par", key="endswith"),
                    ft.dropdown.Option(text="Est", key="=="),
                    ft.dropdown.Option(text="N'est pas", key="!="),
                ]

        operator_dropdown.value = None
        page.update()

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    field_dropdown = ft.Dropdown(
        label="Champ",
        options=[],
        border_color=border_color,
        dense=True,
        expand=6, #60% L
        on_change=lambda e: update_operator_options(),
    )

    operator_dropdown = ft.Dropdown(
        # Opérateur, mais faut que ca rentre proprement dans l'ui
        label="Op",
        #text_style=ft.TextStyle(size=10),
        options=[],
        border_color=border_color,
        dense=True,
        expand=4, #40% L
    )

    value_field = ft.TextField(
        label="Valeur",
        border_color=border_color,
        expand=True,
        dense=True,
    )

    filter = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("Créer un filtre", size=20, weight=ft.FontWeight.BOLD),
                ft.Button(
                    text="Ajouter le filtre",
                    icon=ft.Icons.FILTER_ALT_OUTLINED,
                    on_click=apply_filter,
                ),

            ], ft.MainAxisAlignment.SPACE_BETWEEN,),
            ft.Row([
                field_dropdown,
                operator_dropdown,
            ]),
            value_field
        ])
    )

    # --------------------------------------------------------------- #
    # -------------------------- Filter_lit ------------------------- #
    # --------------------------------------------------------------- #

    active_filters: list[dict] = []

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    def reset_filters(e: ft.ControlEvent):
        nonlocal current_data, active_filters

        if not loaded_data:
            page.snack_bar = ft.SnackBar(ft.Text("Aucune donnée à réinitialiser."))
            page.snack_bar.open = True
            page.update()
            return


        active_filters = []
        filters_view.controls.clear()
        current_data = loaded_data
        data_table.controls = [make_table(current_data)]
        page.update()

    def refresh_filters():
        nonlocal current_data, loaded_data, active_filters

        current_data = loaded_data
        for filter in active_filters:
            current_data = filter_field(current_data, filter["field"], filter["op"], filter["value"])

        data_table.controls = [make_table(current_data)]

    def remove_filter(index: int):
        nonlocal active_filters

        active_filters.pop(index)
        filters_view.controls.pop(index)

        refresh_filters()

        page.update()

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    btn_reset_filters = ft.Button(
        text="Reinitialiser",
        icon=ft.Icons.FILTER_ALT_OFF_OUTLINED,
        on_click=reset_filters,
    )

    btn_save_filter_list = ft.Button(
        text="Sauvegarder les filtres",
        icon=ft.Icons.FILTER_ALT_OUTLINED,
        expand=True,
    )

    filters_view = ft.Column(
        controls=[],
        spacing=5,
    )

    filter_list = ft.Container(
        content=ft.Column([
            ft.Row([
                ft.Text("Liste des filtres", size=20, weight=ft.FontWeight.BOLD),
                btn_reset_filters
            ], ft.MainAxisAlignment.SPACE_BETWEEN),

            btn_save_filter_list,

            filters_view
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
                icon=ft.Icons.FILTER_ALT_OUTLINED,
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
        # TODO : Stats du tableau (maybe avoir un menu de stats a afficher | Nina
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

    text_test = ft.Text("Texte", size=30)

    page_graphique = ft.Container(
        text_test
        # TODO : Proposer plusieurs types de graphique et choisir les champs a ajouter | Nadine
    )

    # --------------------------------------------------------------- #
    # ----------------------- Page : Conversions -------------------- #
    # --------------------------------------------------------------- #

    # FilePicker pour l'export (choix du fichier de sortie) (tweakage de l'autre ilePicker)
    def on_export_file_save(e: ft.FilePickerResultEvent):
        nonlocal loaded_data

        if not e.path:
            return  # User annule le save-as

        target_format = file_type_conversion_dropdown.value

        # Verif si le fichier chargé a quelque chose
        if not loaded_data:
            page.open(ft.SnackBar(
                bgcolor=btn_dark_blue_bg_color,
                content=ft.Row(
                    [
                        ft.Text(
                            "Aucune donnée chargée à convertir.",
                            color=btn_dark_blue_txt_color,),
                    ],alignment=ft.MainAxisAlignment.END,),
            ))
            page.update()
            return

        match target_format:
            case "xml":
                api.save_xml(loaded_data, e.path)
            case "json":
                api.save_json(loaded_data, e.path)
            case "yaml":
                api.save_yaml(loaded_data, e.path)
            case "csv":
                api.save_csv(loaded_data, e.path)
            case _:
                page.open(ft.SnackBar(
                    bgcolor=btn_dark_blue_bg_color,
                    content=ft.Row(
                        [
                            ft.Text(
                                "Ç̴̭͙̦͉̍̄̑͆̔̕̕͠'̷̢̼̩̘͈͔̹̦̿͊͌͜͜e̶̖͐͛̍̃͒͆̆̽͝s̷̢͕̺͇̻̅̀̕͠t̵̛̛̼̤̼̺̫͗̆̂̈́̃͋͊͜ ̸̗̣̱̬̝͉̐͐̈́ͅf̷̤̞̤̟͓͓͖̳̓̐ͅą̸͇̰̙̪͍̫̆̽̂ͅí̴̟͎͈̯̮̫̦̩̦̽̔̏͋͑͘̚ẗ̵̘ ̴͖̝̺͙͎̩͉̬̳͊͆͆̊͑̈́̀̀̎ȩ̶̦͕͔̻̀̄̔͊̈́̄͠x̵̛̫̱̰̘̦̦̲̤͂̐̆͝p̴̡̈́̐̑͑̈̕r̷̙͈̗̼̗̝̼̓͊͝͝ͅẻ̴̢͖͕͈̟̭̪̔̊̓͠s̴̡͔̖͒̊̊͊̽̈́͒̽̓̀.",
                                color=btn_dark_blue_txt_color, ),
                        ], alignment=ft.MainAxisAlignment.END, ),
                ))
                page.update()
                return

        page.snack_bar = ft.SnackBar(ft.Text(f"Fichier exporté : {e.path}"))
        page.snack_bar.open = True
        page.update()

    export_file_picker = ft.FilePicker(on_result=on_export_file_save)
    page.overlay.append(export_file_picker)

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    def conversion(e: ft.ControlEvent):
        nonlocal loaded_data

        if not loaded_data:
            page.open(ft.SnackBar(
                bgcolor=btn_dark_blue_bg_color,
                content=ft.Row(
                    [
                        ft.Text(
                            "Aucune donnée à convertir.",
                            color=btn_dark_blue_txt_color,),
                    ],alignment=ft.MainAxisAlignment.END,),
            ))
            page.update()
            return

        conversion_format = file_type_conversion_dropdown.value

        if not conversion_format:
            page.open(ft.SnackBar(
                bgcolor=btn_dark_blue_bg_color,
                content=ft.Row(
                    [
                        ft.Text(
                            "Aucun format d'export selectionné.",
                            color=btn_dark_blue_txt_color,),
                    ],alignment=ft.MainAxisAlignment.END,),
            ))
            page.update()
            return

        # Nom du fichier par default
        base_name = file_label.value.split(".")[0] if "." in file_label.value else file_label.value
        suggested_name = f"{base_name}_export.{conversion_format}"

        # Ouvre la fenetre "Enregistrer sous"
        export_file_picker.save_file(
            file_name=suggested_name,
            allowed_extensions=[conversion_format],
        )

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    # Dropdown format d'export
    file_type_conversion_dropdown = ft.Dropdown(
        label="Format d'export",
        options=[ft.dropdown.Option(opt) for opt in export_options],
        border_color=border_color,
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
        on_click=conversion,
    )

    page_conversions = ft.Container(
        padding=60,
        expand=True,
        content=ft.Container(
            padding=40,
            border_radius=8,
            border=ft.border.all(1, border_color),
            expand=True,
            alignment=ft.alignment.center,
            content=ft.Column(
                [

                    # Dropdown choix du type de l'export
                    ft.Row(
                        [
                        file_label_conversion,
                        file_type_conversion_dropdown
                        ],alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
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
