from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AnaEkran(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=40, spacing=20, **kwargs)
        self.add_widget(Label(text="hh", font_size=32))
        self.add_widget(Label(text="Termux ile derlendi!", font_size=18))
        self.add_widget(Button(text="Kapat", size_hint=(1, 0.3),
                               on_release=lambda x: App.get_running_app().stop()))

class Uygulama(App):
    def build(self):
        self.title = "hh"
        return AnaEkran()

if __name__ == "__main__":
    Uygulama().run()
