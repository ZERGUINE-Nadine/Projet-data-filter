import flet as ft
import data_io.api_io as api

from app.app_state import AppState


def build_page_conversions(
    page: ft.Page,
    state: AppState,
    export_options: list[str],
    allowed_extensions: list[str],
    border_color: str,
    btn_dark_blue_bg_color: str,
    btn_dark_blue_txt_color: str,
) -> ft.Control:
    # --------------------------------------------------------------- #
    # ----------------------- Page : Conversions -------------------- #
    # --------------------------------------------------------------- #

    file_label_conversion = state.file_label_conversion
    file_label = state.file_label

    # FilePicker pour l'export (choix du fichier de sortie) (tweakage de l'autre ilePicker)
    def on_export_file_save(e: ft.FilePickerResultEvent):

        if not e.path:
            return  # User annule le save-as

        target_format = file_type_conversion_dropdown.value

        # Verif si le fichier chargé a quelque chose
        if not state.loaded_data:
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
                api.save_xml(state.loaded_data, e.path)
            case "json":
                api.save_json(state.loaded_data, e.path)
            case "yaml":
                api.save_yaml(state.loaded_data, e.path)
            case "csv":
                api.save_csv(state.loaded_data, e.path)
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

        if not state.loaded_data:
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
    def on_choose_file(e: ft.ControlEvent):
        # On réutilise le file_picker principal si présent
        if state.file_picker is not None:
            state.file_picker.pick_files(
                allow_multiple=False,
                allowed_extensions=allowed_extensions,
            )

    choose_file_btn_conversion = ft.ElevatedButton(
        expand=True,
        width=float("inf"),
        on_click=on_choose_file,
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

    return page_conversions
