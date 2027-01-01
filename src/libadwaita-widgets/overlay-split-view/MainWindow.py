# -*- coding: utf-8 -*-
"""Python - PyGObject - GTK."""

import gi

gi.require_version(namespace="Gtk", version="4.0")
gi.require_version(namespace="Adw", version="1")

from gi.repository import Adw, Gio, GObject, Gtk

Adw.init()


class ExampleWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title(title="Python - PyGObject - GTK")
        self.set_default_size(width=683, height=384)

        split_view = Adw.OverlaySplitView.new()
        self.set_content(content=split_view)

        sidebar_toolbar = Adw.ToolbarView.new()
        sidebar_header = Adw.HeaderBar.new()
        sidebar_header.set_show_title(show_title=False)
        sidebar_toolbar.add_top_bar(widget=sidebar_header)

        list_box = Gtk.ListBox.new()
        list_box.set_selection_mode(mode=Gtk.SelectionMode.SINGLE)
        list_box.add_css_class(css_class="navigation-sidebar")
        for i in range(1, 4):
            label = Gtk.Label.new(str=f"Item {i:02d}")
            label.set_halign(align=Gtk.Align.START)
            row = Gtk.ListBoxRow.new()
            row.set_child(child=label)
            list_box.append(child=row)
        sidebar_toolbar.set_content(content=list_box)
        split_view.set_sidebar(sidebar=sidebar_toolbar)

        content_toolbar = Adw.ToolbarView.new()
        content_header = Adw.HeaderBar.new()
        toggle_button = Gtk.ToggleButton.new()
        toggle_button.set_icon_name(icon_name="sidebar-show-symbolic")
        toggle_button.set_tooltip_text(text="Toggle Sidebar")
        toggle_button.bind_property(
            "active",
            split_view,
            "show-sidebar",
            GObject.BindingFlags.BIDIRECTIONAL | GObject.BindingFlags.SYNC_CREATE,
        )
        content_header.pack_start(child=toggle_button)
        content_toolbar.add_top_bar(widget=content_header)

        status_page = Adw.StatusPage.new()
        status_page.set_icon_name(icon_name="sidebar-show-symbolic")
        status_page.set_title(title="Adw.OverlaySplitView")
        status_page.set_description(
            description="Sidebar and content side by side or as an overlay.",
        )
        content_toolbar.set_content(content=status_page)
        split_view.set_content(content=content_toolbar)

        condition = Adw.BreakpointCondition.new_length(
            type=Adw.BreakpointConditionLengthType.MAX_WIDTH,
            value=550,
            unit=Adw.LengthUnit.SP,
        )
        adw_breakpoint = Adw.Breakpoint.new(condition=condition)
        adw_breakpoint.add_setter(
            object=split_view,
            property="collapsed",
            value=True,
        )
        self.add_breakpoint(breakpoint=adw_breakpoint)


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
