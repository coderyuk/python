from kivy.config import Config

# Must be set before any other Kivy imports to prevent Pygame GL viewport desync
Config.set("graphics", "width", "360")
Config.set("graphics", "height", "640")
Config.set("graphics", "resizable", "1")

from kivy.animation import Animation
from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.screenmanager import Screen

Window.clearcolor = (0.08, 0.10, 0.14, 1)

KV = """
#:import dp kivy.metrics.dp
#:import FadeTransition kivy.uix.screenmanager.FadeTransition

<DrawerButton@Button>:
    size_hint_y: None
    height: "52dp"
    background_normal: ""
    background_color: (0.13, 0.17, 0.24, 1) if self.state == 'normal' else (0.22, 0.32, 0.46, 1)
    color: 0.92, 0.95, 1, 1
    font_size: "15sp"
    halign: "left"
    valign: "middle"
    text_size: self.size
    padding: ["20dp", "0dp"]

<ContentScreen>:
    AnchorLayout:
        anchor_x: "center"
        anchor_y: "center"
        padding: "24dp"

        BoxLayout:
            orientation: "vertical"
            size_hint: 0.9, None
            height: self.minimum_height
            spacing: "14dp"

            Label:
                text: root.title
                font_size: "24sp"
                bold: True
                color: 1, 1, 1, 1
                size_hint_y: None
                height: self.texture_size[1]
                halign: "center"
                valign: "middle"

            Label:
                text: root.subtitle
                font_size: "15sp"
                color: 0.70, 0.76, 0.85, 1
                size_hint_y: None
                height: self.texture_size[1]
                halign: "center"
                valign: "middle"
                text_size: self.width, None

ShieldRoot:
    # 1. Main Viewport
    BoxLayout:
        orientation: "vertical"
        size_hint: 1, 1

        # Header Bar
        BoxLayout:
            size_hint_y: None
            height: "56dp"
            padding: ["8dp", "4dp"]
            spacing: "10dp"
            canvas.before:
                Color:
                    rgba: 0.10, 0.13, 0.18, 1
                Rectangle:
                    pos: self.pos
                    size: self.size

            # Top-left Hamburger Button
            Button:
                size_hint: None, None
                size: "44dp", "44dp"
                pos_hint: {"center_y": 0.5}
                background_normal: ""
                background_color: (0.16, 0.20, 0.28, 1) if self.state == 'down' else (0, 0, 0, 0)
                on_release: root.toggle_drawer()
                canvas.after:
                    Color:
                        rgba: (0.35, 0.70, 1, 1) if self.state == 'down' else (0.9, 0.95, 1, 1)
                    RoundedRectangle:
                        pos: int(self.x + dp(10)), int(self.y + dp(28))
                        size: int(self.width - dp(20)), int(dp(3))
                        radius: [dp(1.5)]
                    RoundedRectangle:
                        pos: int(self.x + dp(10)), int(self.y + dp(20))
                        size: int(self.width - dp(20)), int(dp(3))
                        radius: [dp(1.5)]
                    RoundedRectangle:
                        pos: int(self.x + dp(10)), int(self.y + dp(12))
                        size: int(self.width - dp(20)), int(dp(3))
                        radius: [dp(1.5)]

            Label:
                text: "SHIELD"
                font_size: "20sp"
                bold: True
                color: 0.35, 0.70, 1, 1
                halign: "left"
                valign: "middle"
                text_size: self.size

        # Pages Container
        ScreenManager:
            id: sm
            transition: FadeTransition(duration=0.15)

            ContentScreen:
                name: "home"
                title: "Home Dashboard"
                subtitle: "Welcome to Shield.\\nTap the top-left menu to explore modules."

            ContentScreen:
                name: "about"
                title: "About Us"
                subtitle: "Shield Mobile Core\\nBuilt for lightweight, real-time device monitoring."

            ContentScreen:
                name: "projects"
                title: "Projects"
                subtitle: "• Network Vulnerability Probe\\n• Biometric Shield Vault\\n• Encrypted Peer Relay"

            ContentScreen:
                name: "members"
                title: "Team Members"
                subtitle: "• Lead Architect\\n• Security Researcher\\n• Mobile Platform Engineer"

            ContentScreen:
                name: "contact"
                title: "Contact & Support"
                subtitle: "Reach our core engineering unit at:\\nsupport@shieldapp.local\\nPGP Fingerprint verified."

    # 2. Touch Backdrop (blocks background taps only when drawer is active)
    Button:
        id: scrim
        size_hint: 1, 1
        pos_hint: {"x": 0, "y": 0}
        opacity: 0
        disabled: True
        background_normal: ""
        background_color: 0, 0, 0, 0.65
        on_release: root.close_drawer()

    # 3. Slide-Out Sidebar
    BoxLayout:
        id: drawer
        orientation: "vertical"
        size_hint_x: None
        width: "270dp"
        size_hint_y: 1
        x: -dp(270)
        padding: ["0dp", "16dp", "0dp", "16dp"]
        spacing: "4dp"
        canvas.before:
            Color:
                rgba: 0.11, 0.14, 0.20, 1
            Rectangle:
                pos: self.pos
                size: self.size
            Color:
                rgba: 0.18, 0.24, 0.34, 1
            Line:
                points: [self.right, self.y, self.right, self.top]
                width: 1

        # Sidebar Header
        BoxLayout:
            size_hint_y: None
            height: "56dp"
            padding: ["20dp", "0dp"]
            Label:
                text: "SHIELD NAVIGATION"
                font_size: "16sp"
                bold: True
                color: 0.35, 0.70, 1, 1
                halign: "left"
                valign: "middle"
                text_size: self.size

        Widget:
            size_hint_y: None
            height: "10dp"

        # Sidebar Navigation Tabs
        DrawerButton:
            text: "🏠   Home"
            on_release: root.navigate_to("home")

        DrawerButton:
            text: "ℹ️   About Us"
            on_release: root.navigate_to("about")

        DrawerButton:
            text: "📁   Projects"
            on_release: root.navigate_to("projects")

        DrawerButton:
            text: "👥   Members"
            on_release: root.navigate_to("members")

        DrawerButton:
            text: "✉️   Contact"
            on_release: root.navigate_to("contact")

        Widget:
            size_hint_y: 1
"""


class ContentScreen(Screen):
    title = StringProperty("")
    subtitle = StringProperty("")


class ShieldRoot(FloatLayout):
    drawer_open = False

    def toggle_drawer(self):
        if self.drawer_open:
            self.close_drawer()
        else:
            self.open_drawer()

    def open_drawer(self):
        self.drawer_open = True
        self.ids.scrim.disabled = False
        Animation(opacity=1, duration=0.2).start(self.ids.scrim)
        Animation(x=0, duration=0.22, t="out_quad").start(self.ids.drawer)

    def close_drawer(self):
        self.drawer_open = False
        self.ids.scrim.disabled = True
        Animation(opacity=0, duration=0.2).start(self.ids.scrim)
        Animation(x=-self.ids.drawer.width, duration=0.22, t="out_quad").start(
            self.ids.drawer
        )

    def navigate_to(self, screen_name):
        self.ids.sm.current = screen_name
        self.close_drawer()


class ShieldApp(App):
    def build(self):
        self.title = "Shield"
        return Builder.load_string(KV)


if __name__ == "__main__":
    ShieldApp().run()
