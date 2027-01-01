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

        list_box = Gtk.ListBox.new()
        list_box.set_selection_mode(mode=Gtk.SelectionMode.NONE)
        list_box.set_valign(align=Gtk.Align.START)
        list_box.add_css_class(css_class="boxed-list")
        adw_clamp.set_child(child=list_box)

        for i in range(1, 3):
            hbox = Gtk.Box.new(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
            hbox.set_margin_top(margin=12)
            hbox.set_margin_end(margin=12)
            hbox.set_margin_bottom(margin=12)
            hbox.set_margin_start(margin=12)

            label = Gtk.Label.new(str=f"Custom PreferencesRow {i:02d}")
            label.set_hexpand(expand=True)
            label.set_halign(align=Gtk.Align.START)
            hbox.append(child=label)

            row = Adw.PreferencesRow.new()
            row.set_title(title=f"Adw.PreferencesRow {i:02d}")
            row.set_child(child=hbox)
            list_box.append(child=row)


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
