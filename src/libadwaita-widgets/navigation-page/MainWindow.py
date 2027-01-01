# -*- coding: utf-8 -*-
"""Python - PyGObject - GTK."""

import gi

gi.require_version(namespace="Gtk", version="4.0")
gi.require_version(namespace="Adw", version="1")

from gi.repository import Adw, Gio, GLib, Gtk

Adw.init()


class ExampleWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title(title="Python - PyGObject - GTK")
        self.set_default_size(width=683, height=384)

        adw_navigation_view = Adw.NavigationView.new()
        self.set_content(content=adw_navigation_view)

        toolbar_view_01 = Adw.ToolbarView.new()
        toolbar_view_01.add_top_bar(widget=Adw.HeaderBar.new())

        button = Gtk.Button.new_with_label(label="Go to Page 02")
        button.set_halign(align=Gtk.Align.CENTER)
        button.set_action_name(action_name="navigation.push")
        button.set_action_target_value(
            target_value=GLib.Variant.new_string("page-02"),
        )
        button.add_css_class(css_class="pill")
        button.add_css_class(css_class="suggested-action")

        status_page_01 = Adw.StatusPage.new()
        status_page_01.set_icon_name(icon_name="go-next-symbolic")
        status_page_01.set_title(title="Adw.NavigationPage")
        status_page_01.set_description(
            description="A page within Adw.NavigationView.",
        )
        status_page_01.set_child(child=button)
        toolbar_view_01.set_content(content=status_page_01)

        page_01 = Adw.NavigationPage.new(child=toolbar_view_01, title="Page 01")
        page_01.set_tag(tag="page-01")
        adw_navigation_view.add(page=page_01)

        toolbar_view_02 = Adw.ToolbarView.new()
        toolbar_view_02.add_top_bar(widget=Adw.HeaderBar.new())

        status_page_02 = Adw.StatusPage.new()
        status_page_02.set_icon_name(icon_name="go-previous-symbolic")
        status_page_02.set_title(title="Page 02")
        status_page_02.set_description(
            description="Use the back button in the header bar.",
        )
        toolbar_view_02.set_content(content=status_page_02)

        page_02 = Adw.NavigationPage.new(child=toolbar_view_02, title="Page 02")
        page_02.set_tag(tag="page-02")
        adw_navigation_view.add(page=page_02)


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
    import sys

    app = ExampleApplication()
    app.run(sys.argv)
