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
        self.tab_count = 0

        self.tab_view = Adw.TabView.new()

        self.tab_overview = Adw.TabOverview.new()
        self.tab_overview.set_view(view=self.tab_view)
        self.tab_overview.set_enable_new_tab(enable_new_tab=True)
        self.tab_overview.connect("create-tab", self.on_create_tab)
        self.set_content(content=self.tab_overview)

        adw_toolbar_view = Adw.ToolbarView.new()
        adw_toolbar_view.set_content(content=self.tab_view)
        self.tab_overview.set_child(child=adw_toolbar_view)

        adw_header_bar = Adw.HeaderBar.new()
        new_tab_button = Gtk.Button.new_from_icon_name(icon_name="tab-new-symbolic")
        new_tab_button.set_tooltip_text(text="New Tab")
        new_tab_button.connect("clicked", self.on_new_tab_clicked)
        adw_header_bar.pack_start(child=new_tab_button)

        tab_button = Adw.TabButton.new()
        tab_button.set_view(view=self.tab_view)
        tab_button.connect("clicked", self.on_tab_button_clicked)
        adw_header_bar.pack_end(child=tab_button)
        adw_toolbar_view.add_top_bar(widget=adw_header_bar)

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

    def on_new_tab_clicked(self, button):
        self.add_new_tab()

    def on_tab_button_clicked(self, button):
        self.tab_overview.set_open(open=True)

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
    import sys

    app = ExampleApplication()
    app.run(sys.argv)
