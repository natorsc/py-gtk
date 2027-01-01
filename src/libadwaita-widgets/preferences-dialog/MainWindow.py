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

        vbox = Gtk.Box.new(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        vbox.set_margin_top(margin=12)
        vbox.set_margin_end(margin=12)
        vbox.set_margin_bottom(margin=12)
        vbox.set_margin_start(margin=12)
        adw_toolbar_view.set_content(content=vbox)

        button = Gtk.Button.new_with_label(label="Open Preferences")
        button.set_vexpand(expand=True)
        button.set_valign(align=Gtk.Align.CENTER)
        button.set_halign(align=Gtk.Align.CENTER)
        button.connect("clicked", self.on_button_clicked)
        vbox.append(child=button)

    def on_button_clicked(self, button):
        preferences_dialog = Adw.PreferencesDialog.new()

        page = Adw.PreferencesPage.new()
        page.set_title(title="General")
        page.set_icon_name(icon_name="preferences-system-symbolic")

        group = Adw.PreferencesGroup.new()
        group.set_title(title="Appearance")
        group.set_description(description="Configure application preferences.")

        switch_row = Adw.SwitchRow.new()
        switch_row.set_title(title="Enable Option")
        switch_row.set_subtitle(subtitle="Toggle a preference setting")
        group.add(child=switch_row)

        page.add(group=group)
        preferences_dialog.add(page=page)
        preferences_dialog.present(parent=self)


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
