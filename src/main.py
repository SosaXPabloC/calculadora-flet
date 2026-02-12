import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora TAP"
    page.window_width = 300
    page.window_height = 500

    display = ft.TextField(value="0", read_only=True)

    def crear_boton(valor):
        return ft.ElevatedButton(
            valor,          # ← texto como primer argumento
            data=valor,     # ← guardamos el valor aquí
            on_click=click_boton
        )

    def click_boton(e):
        valor = e.control.data  # ← obtenemos desde data

        if valor == "C":
            display.value = "0"

        elif valor == "=":
            try:
                display.value = str(eval(display.value))
            except:
                display.value = "Error"

        else:
            if display.value == "0" or display.value == "Error":
                display.value = valor
            else:
                display.value += valor

        page.update()

    page.add(
        display,
        ft.Row([crear_boton("7"), crear_boton("8"), crear_boton("9")]),
        ft.Row([crear_boton("4"), crear_boton("5"), crear_boton("6")]),
        ft.Row([crear_boton("1"), crear_boton("2"), crear_boton("3")]),
        ft.Row([crear_boton("0"), crear_boton("C"), crear_boton("=")]),
        ft.Row([crear_boton("+"), crear_boton("-"), crear_boton("*"), crear_boton("/")]),
    )

ft.app(target=main)
