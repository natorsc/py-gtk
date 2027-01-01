# -*- coding: utf-8 -*-
"""Python - PyGObject - GTK."""

import gi

gi.require_version(namespace="Gtk", version="4.0")
gi.require_version(namespace="Adw", version="1")

from gi.repository import Adw, Gio, Gtk

Adw.init()


class ExampleWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title(title="Python - PyGObject - GTK")
        self.set_default_size(width=683, height=384)

        adw_toolbar_view = Adw.ToolbarView.new()
        self.set_content(content=adw_toolbar_view)

        adw_header_bar = Adw.HeaderBar.new()
        adw_toolbar_view.add_top_bar(widget=adw_header_bar)

        adw_clamp = Adw.Clamp.new()
        adw_clamp.set_margin_top(margin=12)
        adw_clamp.set_margin_end(margin=12)
        adw_clamp.set_margin_bottom(margin=12)
        adw_clamp.set_margin_start(margin=12)
        adw_toolbar_view.set_content(content=adw_clamp)

        header_suffix = Gtk.Button.new_from_icon_name(icon_name="list-add-symbolic")
        header_suffix.set_tooltip_text(text="Add")
        header_suffix.add_css_class(css_class="flat")
        header_suffix.connect("clicked", self.on_button_clicked)

        adw_preferences_group = Adw.PreferencesGroup.new()
        adw_preferences_group.set_title(title="Adw.PreferencesGroup")
        adw_preferences_group.set_description(
            description="A group of preference rows.",
        )
        adw_preferences_group.set_header_suffix(suffix=header_suffix)
        adw_clamp.set_child(child=adw_preferences_group)

        row_01 = Adw.ActionRow.new()
        row_01.set_title(title="Item 01")
        row_01.set_subtitle(subtitle="First preference row")
        adw_preferences_group.add(child=row_01)

        row_02 = Adw.ActionRow.new()
        row_02.set_title(title="Item 02")
        row_02.set_subtitle(subtitle="Second preference row")
        adw_preferences_group.add(child=row_02)

    def on_button_clicked(self, button):
        print("Header suffix button clicked.")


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
