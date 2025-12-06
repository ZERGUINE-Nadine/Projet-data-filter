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

        state.numeric_fields = detect_numeric_fields(state.loaded_data)
        field_selector.options = [
            ft.dropdown.Option(f)
            for f in state.numeric_fields
        ]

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
                ft.Text("Ce champ ne contient pas de valeurs numériques valides")
            )
            page.update()
            return

        # ----------- BAR CHART ----------- #
        if chart_type_selector.value == "Bar":
            groups = [
                ft.BarChartGroup(
                    x=i,
                    bar_rods=[ft.BarChartRod(from_y=0, to_y=v, width=15)]
                )
                for i, v in enumerate(values)
            ]

            chart = ft.BarChart(
                bar_groups=groups,
                left_axis=ft.ChartAxis(),
                bottom_axis=ft.ChartAxis(),
                border=ft.border.all(1, ft.colors.GREY),
            )

        # ----------- LINE CHART ----------- #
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
                        color=ft.colors.BLUE,
                    )
                ],
                left_axis=ft.ChartAxis(),
                bottom_axis=ft.ChartAxis(),
            )

        chart_container.controls.append(chart)
        page.update()



    chart_type_selector = ft.Dropdown(
        label="Type de graphique",
        options=[
            ft.dropdown.Option("Bar"),
            ft.dropdown.Option("Line"),
        ],
        value="Bar",
        width=200,
        on_change=update_chart,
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
