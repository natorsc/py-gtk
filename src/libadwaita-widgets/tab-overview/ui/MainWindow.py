# -*- coding: utf-8 -*-
"""Python - PyGObject - GTK."""

import pathlib
import sys

import gi

gi.require_version(namespace="Gtk", version="4.0")
gi.require_version(namespace="Adw", version="1")

from gi.repository import Adw, Gio, Gtk

BASE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR.parent.parent.parent / "scripts"))

from blp import blp_to_ui

UI_FILE = BASE_DIR / "MainWindow.ui"
BLP_FILE = BASE_DIR / "MainWindow.blp"
blp_to_ui(file=BLP_FILE)


Adw.init()


@Gtk.Template(filename=UI_FILE)
class ExampleWindow(Adw.ApplicationWindow):
    __gtype_name__ = "ExampleWindow"

    tab_overview = Gtk.Template.Child(name="tab_overview")
    tab_view = Gtk.Template.Child(name="tab_view")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tab_count = 0
        self.add_new_tab()
        self.add_new_tab()

    def add_new_tab(self):
        self.tab_count += 1
        page_content = Adw.StatusPage.new()
        page_content.set_title(title=f"Tab {self.tab_count}")
        page = self.tab_view.append(child=page_content)
        page.set_title(title=f"Tab {self.tab_count}")
        self.tab_view.set_selected_page(selected_page=page)
        return page

    @Gtk.Template.Callback()
    def on_new_tab_clicked(self, button):
        self.add_new_tab()

    @Gtk.Template.Callback()
    def on_tab_button_clicked(self, button):
        self.tab_overview.set_open(open=True)

    @Gtk.Template.Callback()
    def on_create_tab(self, tab_overview):
        return self.add_new_tab()


class ExampleApplication(Adw.Application):
    def __init__(self):
        super().__init__(
            application_id="br.com.justcode.Gtk",
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS,
        )

        self.create_action("quit", self.exit_app, ["<primary>q"])

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = ExampleWindow(application=self)
        win.present()

    def do_startup(self):
        Adw.Application.do_startup(self)

    def do_shutdown(self):
        Adw.Application.do_shutdown(self)

    def exit_app(self, action, param):
        self.quit()

    def create_action(self, name, callback, shortcuts=None):
        action = Gio.SimpleAction.new(name=name, parameter_type=None)
        action.connect("activate", callback)
        self.add_action(action=action)
        if shortcuts:
            self.set_accels_for_action(
                detailed_action_name=f"app.{name}",
                accels=shortcuts,
            )


if __name__ == "__main__":
    app = ExampleApplication()
    app.run(sys.argv)
