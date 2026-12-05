
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import platform
import hashlib
import os

class SajoodiApp(App):
    def build(self):
        Window.clearcolor = get_color_from_hex("#101522")
        layout = BoxLayout(orientation="vertical", padding=20, spacing=12)

        title = Label(
            text="[b]SAJOODI SECURITY[/b]\n[ color=#00D9FF ]DEFENSIVE SECURITY[/color]",
            markup=True, font_size=25
        )
        layout.add_widget(title)

        self.result = Label(text="مرحباً بك في نظام سجودي الأمني", font_size=17)
        layout.add_widget(self.result)

        buttons = [
            ("معلومات الجهاز", self.device),
            ("فحص الملفات المحلية", self.scan),
            ("بصمة SHA-256", self.hash_file),
            ("حول البرنامج", self.about)
        ]

        for name, action in buttons:
            btn = Button(text=name, size_hint_y=None, height=55,
                         background_normal="", background_color=(0, 0.55, 0.8, 1))
            btn.bind(on_press=action)
            layout.add_widget(btn)

        return layout

    def device(self, instance):
        self.result.text = (
            f"النظام: {platform.system()}\n"
            f"المعمارية: {platform.machine()}\n"
            f"Python: {platform.python_version()}"
        )

    def scan(self, instance):
        folder = self.user_data_dir
        files = os.listdir(folder)
        self.result.text = "فحص محلي للقراءة فقط\n" + "\n".join(files[:15])

    def hash_file(self, instance):
        path = os.path.join(self.user_data_dir, "main.py")
        if os.path.isfile(path):
            with open(path, "rb") as f:
                digest = hashlib.sha256(f.read()).hexdigest()
            self.result.text = "SHA-256:\n" + digest
        else:
            self.result.text = "لا يوجد ملف للفحص داخل مجلد التطبيق"

    def about(self, instance):
        self.result.text = "SAJOODI SECURITY\nنسخة Android\nأداة تعليمية دفاعية"

SajoodiApp().run()
