from dataclasses import dataclass, field
from typing import List, Dict, Optional
import flet as ft


@dataclass
class AppState:
    # Données chargées
    loaded_data: List[Dict] = field(default_factory=list)
    # Données actuellement utilisées et affichées (après filtres)
    current_data: List[Dict] = field(default_factory=list)
    # Liste de filtres utilisées
    active_filters: List[Dict] = field(default_factory=list)

    # Nom fichier
    file_label: ft.Text = ft.Text("Aucun fichier sélectionné", size=12)
    file_label_conversion: ft.Text = ft.Text("Aucun fichier sélectionné", size=20)
    # Titre table
    tab_title: ft.Text = ft.Text(
        "Aucun fichier sélectionné",
        size=18,
        weight=ft.FontWeight.BOLD,
    )

    # Table des données (conteneur)
    data_table: ft.Row = ft.Row(
        controls=[ft.Text("Aucune donnée chargée")],
        scroll=ft.ScrollMode.ALWAYS,
    )

    # Conteneur de Stats
    stats_container: ft.Column = ft.Column(
        controls=[],
        scroll=ft.ScrollMode.ALWAYS,
    )

    # FilePicker principal
    file_picker: Optional[ft.FilePicker] = None
