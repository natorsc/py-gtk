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

        adw_preferences_group = Adw.PreferencesGroup.new()
        adw_clamp.set_child(child=adw_preferences_group)

        adjustment = Gtk.Adjustment.new(
            value=50,
            lower=0,
            upper=100,
            step_increment=1,
            page_increment=10,
            page_size=0,
        )
        spin_row = Adw.SpinRow.new(adjustment=adjustment, climb_rate=1.0, digits=0)
        spin_row.set_title(title="Adw.SpinRow")
        spin_row.set_subtitle(
            subtitle="An Adw.ActionRow with an embedded spin button.",
        )
        spin_row.connect("notify::value", self.on_spin_row_value_changed)
        adw_preferences_group.add(child=spin_row)

    def on_spin_row_value_changed(self, spin_row, _pspec):
        print(f"Value: {spin_row.get_value()}")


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
