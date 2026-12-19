from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

Window.clearcolor = (0.05, 0.05, 0.15, 1)

class LSBEApp(App):
    def build(self):
        self.contador = 0
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        titulo = Label(
            text='LSBE',
            font_size=48,
            bold=True,
            color=(0.2, 0.8, 1, 1),
            size_hint=(1, 0.3)
        )

        subtitulo = Label(
            text='Convertidor de Python a APK\nCreado por LS Blue Studio',
            font_size=18,
            color=(1, 1, 1, 1),
            size_hint=(1, 0.3)
        )

        self.resultado = Label(
            text='Presiona el boton para probar LSBE',
            font_size=20,
            color=(1, 0.9, 0.2, 1),
            size_hint=(1, 0.3)
        )

        self.nombre = TextInput(
            hint_text='Escribe tu nombre aqui',
            font_size=20,
            size_hint=(1, 0.3),
            multiline=False
        )

        boton = Button(
            text='PROBAR LSBE',
            font_size=24,
            bold=True,
            background_color=(0.2, 0.8, 1, 1),
            size_hint=(1, 0.4)
        )
        boton.bind(on_press=self.probar)

        layout.add_widget(titulo)
        layout.add_widget(subtitulo)
        layout.add_widget(self.nombre)
        layout.add_widget(boton)
        layout.add_widget(self.resultado)

        return layout

    def probar(self, instance):
        self.contador += 1
        nombre = self.nombre.text.strip()
        if nombre == '':
            nombre = 'Amigo'
        self.resultado.text = f'Hola {nombre}! LSBE funciona. Click #{self.contador}'

if __name__ == '__main__':
    LSBEApp().run()
