import flet as ft
from app.app_state import AppState


def build_page_graphiques(page: ft.Page, state: AppState) -> ft.Control:

    def detect_numeric_fields(data):
        if not data:
            return []
        return [
            k for k, v in data[0].items()
            if isinstance(v, (int, float))
        ]

    def update_chart(e=None):


        chart_container.controls.clear()

        # Met à jour les champs numériques
        numeric_fields = detect_numeric_fields(state.loaded_data)
        field_selector.options = [
            ft.dropdown.Option(f)
            for f in numeric_fields
        ]

        # Rien à afficher
        if not state.loaded_data or not field_selector.value:
            chart_container.controls.append(
                ft.Text("Aucun graphique à afficher")
            )
            page.update()
            return

        values = [
            item.get(field_selector.value)
            for item in state.loaded_data
            if isinstance(item.get(field_selector.value), (int, float))
        ]

        if not values:
            chart_container.controls.append(
                ft.Text("Aucune valeur numérique valide détectée")
            )
            page.update()
            return

        # Graphique Bar
        if chart_type_selector.value == "Bar":
            groups = [
                ft.BarChartGroup(
                    x=i,
                    bar_rods=[
                        ft.BarChartRod(from_y=0, to_y=v, width=15, color=ft.colors.LIGHT_BLUE)
                    ]
                )
                for i, v in enumerate(values)
            ]

            chart = ft.BarChart(
                bar_groups=groups,
                left_axis=ft.ChartAxis(),
                bottom_axis=ft.ChartAxis(),
                border=ft.border.all(1, ft.colors.GREY),
            )

        # Graphique Ligne
        elif chart_type_selector.value == "Line":
            points = [
                ft.LineChartDataPoint(i, v)
                for i, v in enumerate(values)
            ]

            chart = ft.LineChart(
                data_series=[
                    ft.LineChartData(
                        data_points=points,
                        curved=True,
                        stroke_width=3,
                        color=ft.colors.LIGHT_BLUE,
                    )
                ],
                left_axis=ft.ChartAxis(),
                bottom_axis=ft.ChartAxis(),
            )

        chart_container.controls.append(chart)
        page.update()

    # UI ---------

    chart_type_selector = ft.Dropdown(
        label="Type de graphique",
        options=[
            ft.dropdown.Option("Bar"),
            ft.dropdown.Option("Line"),
        ],
        value="Bar",
        on_change=update_chart,
        width=200,
    )

    field_selector = ft.Dropdown(
        label="Champ numérique",
        options=[],
        width=200,
        on_change=update_chart,
    )

    chart_container = ft.Column()

    page_graphique = ft.Container(
        padding=20,
        content=ft.Column([
            ft.Text("Visualisation des données", size=22, weight="bold"),
            ft.Row([chart_type_selector, field_selector], spacing=20),
            ft.Divider(),
            chart_container
        ])
    )

    return page_graphique
