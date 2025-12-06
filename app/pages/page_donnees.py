import flet as ft
import data_io.api_io as api

from app.app_state import AppState
from app.pages.page_statistiques import make_stats_view

"""
    sidebar + filtres + onglet “Données”
"""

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


def build_sidebar_and_page_donnees(
    page: ft.Page,
    state: AppState,
    allowed_extensions: list[str],
    border_color: str,
) -> tuple[ft.Control, ft.Control]:
    """
    Construit la sidebar et la page 'Données' et les retourne.
    (Le comportement reste identique au code original.)
    """

    # Références vers les contrôles partagés
    file_label = state.file_label
    file_label_conversion = state.file_label_conversion
    tab_title = state.tab_title
    data_table = state.data_table

    stats_container = state.stats_container

    # --------------------------------------------------------------- #
    # ---------------------------- File ----------------------------- #
    # --------------------------------------------------------------- #

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    def on_file_selected(e: ft.FilePickerResultEvent):
        if e.files:
            file_path = e.files[0].path
            file_label.value = file_path.split("\\")[-1]
            file_label_conversion.value = file_path.split("\\")[-1]
            file_format = file_label.value.split(".")[-1].lower()

            match file_format:
                case "xml":
                    state.loaded_data = api.load_xml(file_path)
                case "yaml" | "yml":
                    state.loaded_data = api.load_yaml(file_path)
                case "json":
                    state.loaded_data = api.load_json(file_path)
                case "csv":
                    state.loaded_data = api.load_csv(file_path)
                case _:
                    file_label.value = "Format non supporté"
                    state.loaded_data = []

            state.current_data = state.loaded_data
            data_table.controls = [make_table(state.current_data)]
            if state.loaded_data:
                stats = api.compute_stats(state.loaded_data)
                stats_container.controls = [make_stats_view(stats)]
            else:
                stats_container.controls = [ft.Text("Aucune donnée")]
        else:
            file_label.value = "Aucun fichier sélectionné"
            state.loaded_data = []
            state.current_data = []
            data_table.controls = [make_table(state.loaded_data)]

        # Remplir le dropdwon "champ" avec les entetes (key du premier dico (loaded_data[0].key))
        if state.loaded_data:
            cols = list(state.loaded_data[0].keys())
            field_dropdown.options = [ft.dropdown.Option(col) for col in cols]
        else:
            field_dropdown.options = []

        field_dropdown.value = None  # on reset la sélection

        tab_title.value = file_label.value.split(".")[0]

        page.update()

    file_picker = ft.FilePicker(on_result=on_file_selected)
    page.overlay.append(file_picker)
    state.file_picker = file_picker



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
                    #state.loaded_data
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

    # Liste des filtres actifs
    state.active_filters = []
    active_filters = state.active_filters

    def apply_filter(e: ft.ControlEvent):

        # Pas de data ?
        if not state.loaded_data:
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

        # Kececé comme type ?
        first_value = state.loaded_data[0].get(field)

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
        state.current_data = state.loaded_data
        for f in active_filters:
            try:
                state.current_data = api.filter_field(
                    state.current_data,
                    f["field"],
                    f["op"],
                    f["value"],
                )
            except Exception as ex:
                page.snack_bar = ft.SnackBar(ft.Text(f"Erreur filtre {f['field']} {f['op']} {f['raw_value']} : {ex}"))
                page.snack_bar.open = True
                page.update()
                return

        # Refresh affichage tab
        data_table.controls = [make_table(state.current_data)]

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
        # Si aucun champ sélectionné -> Rien dans le dropdown OP
        if not field_dropdown.value or not state.loaded_data:
            operator_dropdown.value = None
            operator_dropdown.options = []
            page.update()
            return

        first_value = state.loaded_data[0][field_dropdown.value]
        print(first_value)

        # Sinon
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

    filter_container = ft.Container(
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

    # ------------------------------- #
    # ------------- Back ------------ #
    # ------------------------------- #

    def reset_filters(e: ft.ControlEvent):

        if not state.loaded_data:
            page.snack_bar = ft.SnackBar(ft.Text("Aucune donnée à réinitialiser."))
            page.snack_bar.open = True
            page.update()
            return

        active_filters.clear()
        filters_view.controls.clear()
        state.current_data = state.loaded_data
        data_table.controls = [make_table(state.current_data)]
        page.update()

    def refresh_filters():
        state.current_data = state.loaded_data
        for f in active_filters:
            state.current_data = api.filter_field(
                state.current_data,
                f["field"],
                f["op"],
                f["value"],
            )

        data_table.controls = [make_table(state.current_data)]

    def remove_filter(index: int):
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
            filter_container,
            ft.Divider(thickness=2),
            filter_list,
            ft.Divider(thickness=2),
            filter_preset_list,
            ft.Divider(thickness=2),
        ])
    )

    # ------------------------------- #
    # ------------ Front ------------ #
    # ------------------------------- #

    table_view = ft.Column(
        [ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)],
        scroll=ft.ScrollMode.ALWAYS,
    )

    page_donnees = ft.Container(
        padding=20,
        expand=True,
        content=ft.Column([
            tab_title,
            ft.Divider(),
            table_view,
        ],scroll=ft.ScrollMode.ALWAYS,),
    )

    return sidebar, page_donnees
